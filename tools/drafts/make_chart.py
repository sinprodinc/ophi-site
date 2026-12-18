import re
ROOT='/home/claude/ophi-site/'
C=open(ROOT+'src/chart-source.html').read()  # the chart engine (since launch, /chart/ is the redesign)
H=open(ROOT+'draft-home/index.html').read()
hstyle=re.search(r'<style>(.*?)</style>',H,re.S).group(1)
header=re.search(r'(<header class="mast">.*?<audio id="tune"[^>]*></audio>)',H,re.S).group(1)
news=re.search(r'(<section class="news" id="newsletter">.*?</section>)',H,re.S).group(1)
close=re.search(r'(<section class="close">.*?</section>)',H,re.S).group(1)
footer=re.search(r'(<footer>.*?</footer>\n<div class="glow"[^>]*></div>)',H,re.S).group(1)
cursor=re.search(r'(  /\* silver stars turn only while.*?)  /\* reveal \*/',H,re.S).group(1)
ticker=re.search(r'(  /\* ticker \*/.*?)  /\* this season:',H,re.S).group(1)

# --- the shared pieces' styles, scoped so they don't fight the chart's own rules ---
def block(start):
    i=hstyle.index('{',start); d=0
    for j in range(i,len(hstyle)):
        d+= hstyle[j]=='{'; d-= hstyle[j]=='}'
        if d==0: return hstyle[start:j+1]
_m=re.search(r'@media\(max-width:700px\)\{\s*\.masthead',hstyle)
class _M:
    def __init__(s,t): s.t=t
    def group(s,n): return s.t
MEDIA=_M(block(_m.start())) if _m else None
def pick(pat): return '\n'.join(m.group(0) for m in re.finditer(pat,hstyle))
shared='\n'.join([
 pick(r'@font-face\{[^}]*\}'),
 pick(r'\.wave-o(?:::after)?\{[^}]*\}'),
 hstyle[hstyle.index('/* ---------- masthead'):hstyle.index('/* ---------- see your sky')],
 '\n'.join(block(m.start()) for m in re.finditer(r'@keyframes (?:tick|relicf|spin)\b',hstyle)),
 pick(r'\n(?:\.news|\.close|\.pan|footer|\.glow|\.spill|\.deco|\.spin|\.h2|\.label|\.tag)[^{]*\{[^}]*\}'),

 hstyle[hstyle.index('/* ---------- newsletter'):hstyle.index('/* ---------- reveal') if '/* ---------- reveal' in hstyle else len(hstyle)],
])
VARS=":root{--title:'Modern Romance',Georgia,serif;--body:'KIN668',ui-monospace,monospace;--label:'Moms Typewriter','Courier New',monospace;--hand:'Ophi Cedarville',cursive;--pad:clamp(20px,5vw,72px);--max:1180px;--ease:cubic-bezier(.2,.7,.2,1);--cream:#ece7dc;--pencil:#413b32;--gray:#6b655c;--red:#ef5334;--card:#fffdf8}\n"
shared=re.sub(r'(^|\n|,)\.tag(?=[ {:.])',lambda m:m.group(1)+'.news .tag',shared)
def keep_media(m):
    head=m[:m.index('{')+1]; body=m[m.index('{')+1:-1]
    rules=re.findall(r'[^{}]+\{[^{}]*\}',body)
    ok=[r.strip() for r in rules if re.match(r'\s*(\.d-near|\.spin|\.mast|\.masthead|\.ticker|\.news|\.close|\.pan|footer|\.relic|\.hide-sm|\.drift|\.lace)',r)]
    return head+'\n'+'\n'.join(ok)+'\n}'
def filt(css):
    out='';i=0
    while True:
        j=css.find('@media',i)
        if j<0: return out+css[i:]
        k=css.index('{',j); d=0
        for e in range(k,len(css)):
            d+= css[e]=='{'; d-= css[e]=='}'
            if d==0: break
        out+=css[i:j]+keep_media(css[j:e+1]); i=e+1
shared=filt(shared)
OVR=VARS+shared+'\n'+(keep_media(MEDIA.group(1)) if MEDIA else '')+r'''
/* ===== Bri, 27 Nov 2026: the chart page in the new press style. The chart is the visual; this only aligns paper, type, colour. ===== */
:root{--paper:#f2f1ee;--paper-2:#e9e7e2;--paper-hi:#fffdf8;--lilac:#ef5334;--lilac-deep:#6b655c;--shadow:rgba(22,19,16,.0)}
body{background:#f2f1ee url(/assets/press/paper.webp) 0 0/1280px auto repeat}
body::after{display:none}
.news .btn{background:var(--ink);color:var(--paper-hi)}
.news input,.news select{background:transparent!important;border:0!important;border-bottom:1.5px solid var(--ink)!important;box-shadow:none!important}
.band{background:transparent}
.band.ink{background:var(--ink)}
.news .wrap,.close .wrap{max-width:var(--max);margin:0 auto;padding-left:var(--pad);padding-right:var(--pad)}
.news .label{font-family:var(--label);text-transform:uppercase;letter-spacing:.16em;font-size:11.5px}
/* cards: soft paper shadow instead of hard offset blocks */
.card{border:1.5px solid var(--ink);background:var(--paper-hi);box-shadow:0 22px 36px -24px rgba(22,19,16,.45)}
.asp-item.open{box-shadow:0 14px 24px -18px rgba(22,19,16,.4)}
/* buttons: solid ink like every other page, coral on hover */
.btn{background:var(--ink);color:var(--paper-hi);border:1.5px solid var(--ink);box-shadow:none;transition:background .25s,border-color .25s,color .25s}
.btn:hover{transform:none;box-shadow:none;background:var(--red);border-color:var(--red)}
.btn.ghost,.btn.small{background:transparent;color:var(--ink);box-shadow:none}
.btn.ghost:hover,.btn.small:hover{background:var(--ink);color:var(--paper-hi);box-shadow:none}
a.chip:hover{box-shadow:none}
.sticker{box-shadow:none}
input,select{background:var(--paper-hi)!important}
/* section titles: bigger, tighter, the coral highlighter stroke */
.sec-head h2{letter-spacing:-.025em}
/* Go Deeper: the three ways in, matched to the booking page */
.rd-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,2.4vw,30px)}
.rd-grid .card{display:flex;flex-direction:column;gap:.6rem}
.rd-grid .card .btn{margin-top:auto;align-self:flex-start}
.rd-grid .price{font-family:var(--title);font-size:clamp(30px,3vw,40px);line-height:1}
.rd-grid .price small{font-family:var(--label);font-size:11px;letter-spacing:.14em;margin-left:6px}
@media(max-width:820px){.rd-grid{grid-template-columns:1fr}}
.mast{font-family:var(--body)}
.mast h1{margin:0!important}
.headline em{background:none!important}
body{cursor:auto!important}
html body{background:#f2f1ee url(/assets/press/paper.webp) 0 0/1280px auto repeat!important}
/* birth details: black fields, white type */
#castForm input[type=text],#castForm input[type=number],#castForm select{background-color:var(--ink)!important;color:var(--paper-hi);border-color:var(--ink);caret-color:var(--red);color-scheme:dark}
#castForm input::placeholder{color:rgba(255,253,248,.45)}
#castForm input:focus,#castForm select:focus{outline:2px solid var(--red);outline-offset:2px}
#castForm select{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%23fffdf8' stroke-width='1.6'/%3E%3C/svg%3E")!important;background-repeat:no-repeat!important;background-position:right 12px center!important;background-size:12px 8px!important;-webkit-appearance:none;appearance:none;padding-right:34px}
/* Go Deeper: the booking page's own title blocks, small (tape, kicker, price), no cards */
.ggrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(26px,4vw,64px);margin-top:clamp(34px,5vw,60px);align-items:start}
.gcard{position:relative;display:flex;flex-direction:column;align-items:flex-start;text-decoration:none;color:var(--ink);transition:transform .5s var(--ease)}
.gcard:hover{transform:translateY(-10px)}
.ghand{font-family:var(--hand);color:var(--red);font-size:clamp(22px,2vw,28px);line-height:1;margin:0 0 6px;height:32px;display:flex;align-items:flex-end}
.gk{display:flex;align-items:center;gap:10px;font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--pencil);margin:0 0 10px;min-height:28px}
.gk::before{content:"";width:22px;height:1px;background:currentColor}
.gt{position:relative;display:inline-block;font-family:var(--title);font-weight:400;font-size:clamp(34px,3.4vw,50px);line-height:.95;letter-spacing:-.025em;margin:0;padding:.12em .3em .04em;margin-left:-.3em;z-index:0}
.gt span{position:relative;z-index:1}
.gtape{position:absolute;z-index:0;pointer-events:none;max-width:none}
.t-grey .gtape{left:-6%;top:-14%;width:114%;height:124%}
.t-crumple .gtape{left:-7%;top:-22%;width:116%;height:150%;transform:rotate(7deg)}   /* Bri, 28 Nov: Follow-Up gets its tape too (still) */
/* Bri, 28 Nov: kicker, title, price, line, Intake label and Book sit on the same rows in all three */
@supports (grid-template-rows:subgrid){.ggrid{grid-template-rows:repeat(6,auto);row-gap:0}.gcard{display:grid;grid-row:span 6;grid-template-rows:subgrid;justify-items:start;align-content:start}.gcard .ghand,.gcard .gk{align-self:end}.gcard .go{align-self:start;margin-top:14px}}
.gsub{margin:12px 0 0!important}
.t-long .gtape{left:-8%;top:-6%;width:128%;height:112%;opacity:.9}
.ghook{position:absolute;right:-.75em;top:-.2em;width:.6em;z-index:1}
.gsub{font-family:var(--label);font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--pencil);margin:10px 0 0}
.gmeta{display:flex;align-items:baseline;gap:12px;margin-top:14px}
.gp{font-family:var(--title);font-size:clamp(34px,3.2vw,46px);line-height:1}
.gp small{font-family:var(--label);font-size:10px;letter-spacing:.12em;margin-left:5px}
.gl{font-family:var(--label);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--pencil)}
.gtag{font-family:var(--title);font-size:clamp(19px,1.7vw,23px);line-height:1.15;margin:12px 0 16px;text-wrap:balance}
.gcard .go{margin-top:auto;font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase;text-decoration:underline;text-underline-offset:5px}
.gcard:hover .go{color:var(--red)}
/* Bri, 6 Dec 2026: tablets keep the three columns, scaled down; phones stack the three with even spacing
   (the stacked grid used to put a 54px gap between every line inside each reading) */
@media(max-width:999px){.ggrid{gap:clamp(18px,3vw,32px)}.gt{font-size:max(22px,3.4vw)}.gp{font-size:max(22px,3.4vw)}.gtag{font-size:max(15px,1.9vw)}.gmeta{flex-direction:column;align-items:flex-start;gap:6px}.ghook{display:none}}
@media(max-width:640px){.ggrid{display:flex;flex-direction:column;gap:52px;max-width:440px;margin-left:auto;margin-right:auto}
  .gcard{display:flex}.gcard .ghand,.gcard .gk{align-self:flex-start}.gcard .ghand{height:auto;margin-bottom:4px}.gcard .gk{min-height:0}.gmeta{flex-direction:row;align-items:baseline;gap:10px}.gsub:empty{display:none}.gcard .go{margin-top:18px}
  .gt{font-size:clamp(32px,9vw,42px)}.gp{font-size:clamp(30px,8.5vw,38px)}.gtag{font-size:19px;margin:10px 0 0}.ghook{display:block}}
input[type=text],input[type=number],select,textarea{border-width:1.5px}
.chip,.btn.small,.legend span,.leg{border-width:1.5px}
#serpent .card,.band.ink .card{box-shadow:0 22px 36px -24px rgba(22,19,16,.55)}
.cast::before{display:none}
.asp-item.open{border-width:1.5px}
.cast{box-shadow:0 22px 36px -24px rgba(22,19,16,.45)!important}
.results{border-width:1.5px}
.news .tag{border:0;padding:0;margin:0 0 14px;font-size:inherit;letter-spacing:0;text-transform:none;flex-direction:column}
.news h2{color:var(--ink);font-family:var(--title);font-weight:400;letter-spacing:-.025em;line-height:.92;text-transform:none}
.news .btn{font-family:var(--label);font-size:12px;letter-spacing:.14em;padding:13px 22px}
.news label{margin:0}
.rv{opacity:0;transform:translateY(24px);transition:opacity .9s var(--ease),transform .9s var(--ease)}
.rv.in{opacity:1;transform:none}
.mast a{color:inherit}
'''
c=C
# header: the new masthead (with "This Is Your Sky." kept as the page title below it)
a=c.index('<div class="band tight ink chart-mast">'); b=c.index('<div class="band" id="top"')
c=c[:a]+header+'\n<div class="band tight"><div class="wrap"><div class="headline"><h1>This Is Your Sky.</h1><div class="byline">Your natal chart, cast free<span class="gl">&#x2726;</span>Whole sign houses<span class="gl">&#x2726;</span>Readings by Bri Godard</div></div></div></div>\n'+c[b:]
# Go Deeper: the new offers
a=c.index('  <div class="rd-grid">'); b=c.index('</div><!--/signup-->')+len('</div><!--/signup-->')
c=c[:a]+'''  <div class="ggrid">
    <a class="gcard rv" href="/draft-book/#meet-yourself"><p class="ghand">Start here</p><h3 class="gt t-grey"><img class="gtape" src="/assets/press/tape-grey.webp" alt=""><span>Meet Yourself</span><img class="ghook" src="/assets/press/arrow-hook.webp" alt=""></h3><div class="gmeta"><span class="gl">30-minute reading</span></div><p class="gtag">Your foundational chart reading.</p><span class="gsub" aria-hidden="true"></span><span class="go">Book &rarr;</span></a>
    <a class="gcard rv" href="/draft-book/#growth-redirection"><p class="gk">Ready to work through something</p><h3 class="gt t-long"><img class="gtape" src="/assets/press/tape-long.webp" alt=""><span>Growth &amp; Redirection</span></h3><div class="gmeta"><span class="gl">55-minute session</span></div><p class="gtag">Saturn return. Breakup. Job loss. Career change. Feeling unsure...</p><p class="gsub">Intake session</p><span class="go">Book &rarr;</span></a>
    <a class="gcard rv" href="/draft-book/#follow-up"><p class="gk">After your intake</p><h3 class="gt t-crumple"><img class="gtape" src="/assets/press/tape.webp" alt=""><span>Follow-Up Session</span></h3><div class="gmeta"><span class="gl">45-minute session</span></div><p class="gtag">Building, session by session.</p><span class="gsub" aria-hidden="true"></span><span class="go">Book &rarr;</span></a>
  </div>'''+c[b:]
c=c.replace('Go <em>Deeper</em></h2><div class="byline">Meet Yourself<span class="gl">&#x2726;</span>Quickie<span class="gl">&#x2726;</span>Growth &amp; Redirection','Go <em>Deeper</em></h2><div class="byline">Meet Yourself<span class="gl">&#x2726;</span>Growth &amp; Redirection<span class="gl">&#x2726;</span>Follow-Ups')
# footer: newsletter, banner and footer from the other pages
a=c.index('<div class="band ink foot">'); b=c.index('</div></div>',a)+len('</div></div>')
c=c[:a]+news+'\n'+close+'\n'+footer+'\n'+c[b:]
# lilac highlighter strokes become coral
c=re.sub(r' data-hl="[a-z]"','',c)
# Bri, 28 Nov 2026: trines and sextiles are lavender again (swatches keep #6a4fb0)
c=c.replace('%239a7fd0','%23ef5334').replace('#9a7fd0','#ef5334')
c=c.replace("PLACE_PARTS = ['cities-1.txt', 'cities-2.txt', 'cities-3.txt', 'cities-4.txt']","PLACE_PARTS = ['/chart/cities-1.txt', '/chart/cities-2.txt', '/chart/cities-3.txt', '/chart/cities-4.txt']").replace("get('cities.txt')","get('/chart/cities.txt')")

eng_intro = ('<div class="card mr-card" id="rulerCard"></div>',
  '<div class="mr-intro"><span class="label">What\'s a chart ruler?</span><p>Your chart ruler is the planet that rules your rising sign. Where that planet is in your chart shows where life steers you.<span class="mr-gen"> Generate your chart to find it.</span></p></div>\n  <div class="card mr-card" id="rulerCard"></div>')
# ===== Bri, 28 Nov 2026: lavender trines/sextiles, aspect-coloured dots, hover preview while "Show all aspects" is on =====
def eng(a,b):
    global c
    assert c.count(a)==1, a[:80]; c=c.replace(a,b)
eng(*eng_intro)
# Bri, 6 Dec 2026: the Big Three back at the top of the wheel, as three boxes
eng('<div class="meta" id="meta"></div>', '<div class="meta" id="meta"></div>\n  <div class="big3" id="bigThree" aria-label="Your Big Three" hidden></div>')
eng("  $('#meta').innerHTML = bits.join('');\n", """  $('#meta').innerHTML = bits.join('');
  drawBigThree();
""")
eng("function drawMeta() {", """function drawBigThree() {
  var el = $('#bigThree'); if (!el) return;
  var ch = state.chart;
  if (!ch || state.example) { el.hidden = true; el.innerHTML = ''; return; }
  var sun = ch.points.filter(function (p) { return p.id === 'sun'; })[0], moon = ch.points.filter(function (p) { return p.id === 'moon'; })[0],
      asc = ch.timeKnown ? ch.angles.filter(function (a) { return a.id === 'asc'; })[0] : null;
  function box(label, id, p, note) {
    var sign = p ? '<span class="b3-gl" aria-hidden="true">' + SGL[p.sign] + '</span>' + p.signName : 'Unknown';
    var sub = p ? E.fmtDeg(p.deg) + (p.house ? '<span class="b3-dot" aria-hidden="true">&#x2726;</span>' + ord(p.house) + ' house' : '') : '';
    return '<div class="b3" data-id="' + id + '"><p class="b3-k">' + label + '</p><p class="b3-s">' + sign + '</p>' +
      (sub ? '<p class="b3-d">' + sub + '</p>' : '') + (note ? '<p class="b3-n">' + note + '</p>' : '') + '</div>';
  }
  var edge = function (p, w) { return p && (p.deg < w || p.deg > 30 - w); };
  el.innerHTML = box('Sun', 'sun', sun) +
    box('Moon', 'moon', moon, !ch.timeKnown && edge(moon, 7) ? 'Near a sign edge. A birth time would confirm it.' : '') +
    box('Rising', 'asc', asc, !ch.timeKnown ? 'Needs a birth time' : edge(asc, 1) ? 'On a sign edge. Double-check the birth time.' : '');
  el.hidden = false;
}
function drawMeta() {""")
eng("var ln = sv('line', { 'class': 'asp asp-' + as.type, 'data-key': as.key,","var ln = sv('line', { 'class': 'asp asp-' + as.type, 'data-key': as.key, 'data-a': as.a, 'data-b': as.b,")
eng("var hit = sv('line', { 'class': 'hit', 'data-key': as.key,","var hit = sv('line', { 'class': 'hit', 'data-key': as.key, 'data-a': as.a, 'data-b': as.b,")
eng("function applyWheelState() {\n  var f = state.focus, sel = state.userSel ? state.selected : null, linked = {};",
"""/* Bri, 28 Nov 2026: with "Show all aspects" on and nothing clicked, hovering a planet (or its dot, or an angle) shows
   only that point's aspects. Clicking a planet still isolates it; with Show all off, hovering does nothing. Dots on the
   inner circle take the colour of their tightest aspect in view (lavender trines and sextiles, coral squares and
   oppositions). */
var HOV = null;
function hoverWheel() {
  var W = document.getElementById('wheel'); if (!W) return;
  var f = state.focus, hov = (!f && state.showAll && !state.example && HOV) ? HOV : null, vis = visibleAspects(), shown = vis;
  if (hov) { var ax = ANGLE_NAME[hov] ? (hov === 'asc' || hov === 'dsc' ? ['asc', 'dsc'] : ['mc', 'ic']) : [hov];
    shown = vis.filter(function (a) { return ax.indexOf(a.a) >= 0 || ax.indexOf(a.b) >= 0; }); }
  W.classList.toggle('hovering', !!hov);
  var keys = {}, linked = {}, col = {}, skip = {}; shown.forEach(function (a) { keys[a.key] = 1; linked[a.a] = 1; linked[a.b] = 1; });
  if (f) { skip[f] = 1; if (ANGLE_NAME[f]) skip[angleTwin(f)] = 1; } if (hov) { skip[hov] = 1; if (ANGLE_NAME[hov]) skip[angleTwin(hov)] = 1; }
  shown.forEach(function (a) { [a.a, a.b].forEach(function (id) { if (!skip[id] && !col[id]) col[id] = a.type; }); });
  $$('#wheel .asp, #wheel .hit').forEach(function (l) { l.classList.toggle('hv', !!keys[l.getAttribute('data-key')]); });
  $$('#wheel .pl').forEach(function (g) { var id = g.getAttribute('data-id'); g.classList.toggle('hdim', !!hov && !linked[id]); });
  $$('#wheel circle.dot[data-focus]').forEach(function (d) { var t = col[d.getAttribute('data-focus')];
    ['conjunction', 'opposition', 'square', 'trine', 'sextile'].forEach(function (k) { d.classList.toggle('d-' + k, t === k); }); });
}
function applyWheelState() {
  var f = state.focus, sel = state.userSel ? state.selected : null, linked = {};""")
eng("$$('#wheel .asp').forEach(function (l) { var k = l.getAttribute('data-key'); l.classList.toggle('sel', k === sel); l.classList.toggle('dim', !!sel && k !== sel); });\n}",
    "$$('#wheel .asp').forEach(function (l) { var k = l.getAttribute('data-key'); l.classList.toggle('sel', k === sel); l.classList.toggle('dim', !!sel && k !== sel); });\n  hoverWheel();\n}")
eng("$('#focusClear').addEventListener(",
"""(function () { var W = $('#wheel'); if (!W) return;
    W.addEventListener('pointerover', function (ev) { if (ev.pointerType && ev.pointerType !== 'mouse') return;
      var t = ev.target.closest ? ev.target.closest('.pl[data-id], [data-focus]') : null, id = t ? (t.getAttribute('data-id') || t.getAttribute('data-focus')) : null;
      if (id !== HOV) { HOV = id; hoverWheel(); } });
    W.addEventListener('pointerleave', function () { if (HOV) { HOV = null; hoverWheel(); } });
    W.addEventListener('click', function () { HOV = null; }, true); })();
  $('#focusClear').addEventListener(""")
LAV_CSS = """
/* Bri, 6 Dec 2026: the Big Three, three press boxes under the birth details; three across at every width */
.big3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(8px,1.6vw,18px);max-width:760px;margin:-.4rem auto clamp(1.4rem,3vw,2.2rem)}
.big3[hidden]{display:none}
.b3{border:1.5px solid var(--ink);background:var(--paper-hi);padding:clamp(10px,1.6vw,16px) clamp(8px,1.6vw,18px) clamp(10px,1.4vw,14px);text-align:center;box-shadow:0 18px 30px -24px rgba(22,19,16,.45)}
.b3 p{margin:0}
.b3-k{font-family:var(--label);font-size:clamp(9.5px,1vw,11px);letter-spacing:.18em;text-transform:uppercase;color:var(--pencil,#6b655c)}
.b3-s{font-family:var(--title);font-size:clamp(21px,3.6vw,36px);line-height:1;letter-spacing:-.02em;margin:clamp(6px,.9vw,10px) 0 clamp(5px,.7vw,8px)!important;white-space:nowrap}
.b3-gl{color:var(--coral,#ef5334);font-family:var(--body);font-size:.62em;margin-right:.22em;vertical-align:.12em}
.b3-d{font-family:var(--label);font-size:clamp(9px,.95vw,10.5px);letter-spacing:.12em;text-transform:uppercase}
.b3-dot{color:var(--coral,#ef5334);margin:0 .5em}
.b3-n{font-family:var(--body);font-size:clamp(10.5px,1vw,12px);line-height:1.35;color:#413b32;margin-top:6px!important}
@media(max-width:420px){.b3-s{font-size:clamp(17px,5.4vw,21px)}.b3-d .b3-dot{display:block;height:2px;overflow:hidden;visibility:hidden;margin:0}.b3-d{line-height:1.5}}
/* Bri, 28 Nov 2026: a little life back in the math. Lavender for trines and sextiles (lines, dots, aspect symbols). */
:root{--lav:#6a4fb0}
:is(#wheel,#boothWheel) .asp-trine,:is(#wheel,#boothWheel) .asp-sextile{stroke:var(--lav)}
.t-trine,.t-sextile{color:var(--lav)!important}
#wheel circle.dot.d-trine,#wheel circle.dot.d-sextile{fill:var(--lav)}
#wheel circle.dot.d-square,#wheel circle.dot.d-opposition{fill:var(--coral)}
#wheel.hovering .asp:not(.hv),#wheel.hovering .hit:not(.hv){opacity:0!important;pointer-events:none}
#wheel.hovering .pl.hdim{opacity:.28}
/* Bri, 28 Nov 2026: bigger glyphs so people can actually read them */
.asp-gl{font-size:1.9rem!important;letter-spacing:.06em!important;line-height:1}
.asp-gl .t{font-size:.9em!important}
td .gl{font-size:1.55rem!important;width:1.3em!important}
@media (max-width:480px){.asp-gl{font-size:1.5rem!important}td .gl{font-size:1.3rem!important}}
/* "What's a chart ruler?" sits above the ruler card */
/* Bri, 18 Dec 2026: before a chart is cast, no example ruler card, just the prompt to generate */
.mr-gen{display:none}body.empty-chart .mr-gen{display:inline}body.empty-chart #rulerCard{display:none}
.mr-intro{max-width:60rem;margin:0 auto 22px}
.mr-intro p{max-width:62ch}
.mr-intro .label{display:block;font-family:var(--hand);text-transform:none;letter-spacing:0;font-weight:400;color:var(--coral);font-size:clamp(26px,2.4vw,32px);line-height:1.1;margin-bottom:6px}   /* Bri, 28 Nov: coral handwriting */
.mr-intro p{margin:0;color:#413b32}
"""
# old page chrome scripts that the new header replaces
for s in ['chart-music.js','trail.js','menu.js']:
    c=re.sub(r'<script src="/assets/'+re.escape(s)+r'[^"]*"[^>]*></script>','',c)
c=c.replace('</body>','<style>\n'+OVR+'\n</style>\n</body>')
c=c.replace('</body>','<style>'+LAV_CSS+'</style>\n</body>')
js='''<script>
(function(){
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
'''+ticker+'''
'''+cursor+'''
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});} else document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')});
})();
</script>
<div class="draftnote" style="position:fixed;right:14px;bottom:14px;z-index:9999;background:#161310;color:#ece7dc;padding:8px 12px;font-family:'Moms Typewriter',monospace;font-size:11px;letter-spacing:.16em;text-transform:uppercase">Draft chart page, not live</div>
'''
c=c.replace('</body>',js+'</body>')
c=c.replace('<meta name="viewport"','<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"',1)
c=c.replace('href="/chart/">Your Chart</a>','href="/draft-chart/" aria-current="page">Your Chart</a>')
open(ROOT+'draft-chart/index.html','w').write(c); print(len(c))
