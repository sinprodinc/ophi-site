import re, html as H_, sys
sys.path.insert(0,'/home/claude/work'); from spill import spill
H=open('/home/claude/ophi-site/draft-home/index.html').read()
S=open('/home/claude/ophi-site/draft-season/index.html').read()
style=re.search(r'<style>(.*?)</style>',H,re.S).group(1)
beatcss=re.search(r'(\.beats\{list-style:none.*?\.beat \.q\{[^}]*\})',S,re.S).group(1)
header=re.search(r'(<header class="mast">.*?<audio id="tune"[^>]*></audio>)',H,re.S).group(1)
news=re.search(r'(<section class="news" id="newsletter">.*?</section>)',H,re.S).group(1)
close=re.search(r'(<section class="close">.*?</section>)',H,re.S).group(1)
footer=re.search(r'(<footer>.*?</footer>\n<div class="glow"[^>]*></div>)',H,re.S).group(1)
cursor=re.search(r'(  /\* silver stars turn only while.*?)  /\* reveal \*/',H,re.S).group(1)
reveal=re.search(r'(  /\* reveal \*/.*?)\n\}\)\(\);',H,re.S).group(1)
ticker=re.search(r'(  /\* ticker \*/.*?)  /\* this season:',H,re.S).group(1)
seqjs=re.search(r'(  /\* Bri, 27 Nov: sequins drift apart.*?go\(\); \}\);\n)',H,re.S).group(1)
e=H_.escape

HELP=[ # Bri's corkboard notes, verbatim
 ("Kind of like soul therapy","Sometimes, you just need a place to talk things through.","Who you are, where you've been, and where you're headed. Your birth chart gives you an actual map, helping you connect the dots, find your bearings, and walk away with a little more clarity about yourself."),
 ("Seeing your own strengths","The funny thing about your natural gifts is that you might not even recognize them as gifts.","They've always been there, so you assume everyone else has them too. Your chart can shine a light on the parts of yourself you tend to overlook, helping you appreciate what comes naturally and put those strengths to good use."),
 ("Living with intention","Once you understand why you move through life the way you do, autopilot doesn't feel quite so automatic anymore.","Becoming aware of your patterns, strengths, and stumbling blocks gives you more say in how you spend your time, where you put your energy, and who gets to revel in it."),
 ("Making peace with your contradictions","Not every part of you is going to get along.","We're complicated creatures, and sometimes our own instincts pull us in opposite directions. Your chart can help you understand where that friction comes from, when it's useful, and when it might be getting in your way."),
]
PARTS=[('☉︎','Planets','what','Each planet represents a different part of the human experience.','/assets/press/relic-moon.png'),
       ('♈︎','Signs','how','The signs describe how those themes may express themselves.','/assets/stamps/zodiac-wheel.webp'),
       ('XII','Houses','where','The houses show where they may unfold in life.','/assets/stamps/armillary.webp'),
       ('△︎','Aspects','the relationships','The relationships between planets add another layer of complexity.','/assets/stamps/hand-chart.webp')]

CSS=r'''
/* ================= HOW IT WORKS (draft) ================= */
.hfront{position:relative;padding:clamp(50px,7vw,100px) 0 clamp(40px,5vw,70px);text-align:center;overflow:hidden}
.hfront h1{font-family:var(--title);font-weight:400;font-size:clamp(76px,12vw,180px);line-height:.85;letter-spacing:-.04em;position:relative;z-index:1}
.hfront .lead{font-family:var(--title);font-size:clamp(24px,2.6vw,36px);line-height:1.12;max-width:26ch;margin:26px auto 0;position:relative;z-index:1;text-wrap:balance}
.hfront .q{font-family:var(--body);font-size:clamp(15px,1.35vw,18px);line-height:1.6;color:var(--pencil);max-width:min(940px,94%);margin:18px auto 0;position:relative;z-index:1}
.fly{will-change:transform}
.sec-h{display:flex;align-items:baseline;justify-content:space-between;gap:20px;border-bottom:1px solid var(--ink);padding-bottom:12px}
.sec-h h2{font-size:clamp(42px,5.6vw,76px)}
.sec-h .label{color:var(--pencil)}
.hist{position:relative;padding:clamp(40px,6vw,90px) 0;overflow:hidden}
.hist .grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:clamp(30px,5vw,80px);align-items:center}
.hist .big{font-family:var(--title);font-size:clamp(30px,3.4vw,48px);line-height:1.05;letter-spacing:-.015em}
.hist .big em{font-style:italic}
.hist p.b{color:var(--pencil);margin-top:16px;max-width:52ch}
.hist .pics{position:relative;aspect-ratio:1}
.hist .pics img{position:absolute;height:auto}
.chart{position:relative;padding:clamp(50px,7vw,110px) 0;overflow:hidden}
.chart .stage{position:relative;max-width:1180px;margin:clamp(20px,3vw,40px) auto 0;aspect-ratio:16/10}
.chart .wheel{position:absolute;left:50%;top:50%;width:min(56%,560px);aspect-ratio:1;transform:translate(-50%,-50%)}
.chart .wheel img{width:100%;height:100%;animation:spin 160s linear infinite}
@media (max-width:1180px){.big-q .spill{display:none}}   /* Bri, 28 Nov: the sequins next to "ever-changing conversation" sat on the heading on tablets */
.on-touch{display:none}@media (hover:none){.on-hover{display:none}.on-touch{display:inline}}
.chart .horizon{position:absolute;left:12%;right:12%;top:50%;border-top:1.5px dashed var(--ink)}
.chart .horizon span{position:absolute;font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase;background:var(--paper);padding:2px 8px}
.chart .horizon .up{left:0;top:-26px}.chart .horizon .dn{left:0;top:8px}
.tag{position:absolute;z-index:3;display:inline-flex;flex-direction:column;align-items:flex-start;transition:transform .4s var(--ease)}
.tag b{font-family:var(--title);font-weight:400;font-size:clamp(20px,2vw,28px);line-height:1;background:var(--red);color:var(--ink);padding:8px 12px 6px;border-radius:3px 3px 0 0}
.tag span{font-family:var(--body);font-size:12px;line-height:1.5;background:var(--red);color:var(--ink);padding:6px 12px 8px;border-radius:0 3px 3px 3px;max-width:220px}
.tag:hover{transform:rotate(-2deg) scale(1.05)}
.parts{position:relative;padding:clamp(50px,7vw,100px) 0}
.pgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(16px,2.4vw,34px);margin-top:clamp(30px,4vw,50px)}
.part{position:relative;text-align:center;display:flex;flex-direction:column;align-items:center;gap:10px;transition:transform .5s var(--ease)}
.part:hover{transform:translateY(-14px)}
.part .pic{width:100%;aspect-ratio:1;display:grid;place-items:center}
.part .pic img{max-width:66%;max-height:66%;object-fit:contain}
.part .g{font-family:var(--title);font-size:22px}
.part h3{font-family:var(--title);font-weight:400;font-size:clamp(30px,3vw,42px);line-height:1}
.part .w{font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase;background:var(--red);padding:5px 9px}
.part p{font-size:13px;color:var(--pencil);max-width:24ch}
.big-q{position:relative;padding:clamp(60px,9vw,130px) 0;text-align:center}
.big-q p.k{font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--pencil)}
.big-q blockquote{font-family:var(--title);font-size:clamp(50px,7.6vw,118px);line-height:.92;letter-spacing:-.035em;max-width:14ch;margin:18px auto 0}
.big-q blockquote em{font-style:italic}
.big-q .sub{max-width:52ch;margin:24px auto 0;color:var(--pencil)}
.helps{position:relative;padding:clamp(50px,7vw,100px) 0;overflow:hidden}
.hgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));align-items:start;gap:clamp(56px,6vw,90px) clamp(30px,5vw,80px);margin-top:clamp(30px,4vw,50px)}
.clip{position:relative;padding:clamp(26px,3vw,40px) clamp(22px,3vw,36px)}
.clip > .paper{position:absolute;top:0;left:0;right:0;z-index:0;width:100%;height:var(--ph,100%);object-fit:fill;filter:drop-shadow(0 12px 18px rgba(22,19,16,.14))}
.clip > .tp{position:absolute;z-index:0;width:80px;top:-26px;left:-22px;transform:rotate(-38deg)}
.clip > *:not(.paper):not(.tp){position:relative;z-index:1}
.clip .n{font-family:var(--label);font-size:11px;letter-spacing:.16em;color:var(--red)}
.clip h3{font-family:var(--title);font-weight:400;font-size:clamp(28px,2.8vw,40px);line-height:1;margin-top:8px}
.clip .one{font-family:var(--title);font-size:clamp(18px,1.7vw,22px);line-height:1.2;margin-top:12px}
.clip details{margin-top:12px}.clip summary{cursor:pointer;list-style:none;font-family:var(--label);font-size:11px;letter-spacing:.14em;text-transform:uppercase;text-decoration:underline;text-underline-offset:5px;color:var(--pencil)}
.clip summary::-webkit-details-marker{display:none}
.clip details p{margin-top:10px;font-size:13.5px;color:var(--pencil)}
.helps .divide{display:block;width:min(56vw,680px);margin:clamp(60px,8vw,100px) auto 0;position:relative;transform:rotate(-5deg);filter:drop-shadow(0 10px 14px rgba(22,19,16,.12))}
.seen{position:relative;padding:clamp(60px,8vw,120px) 0;text-align:center;overflow:hidden}
.seen h2{font-size:clamp(56px,8.6vw,130px);max-width:11ch;margin:0 auto;line-height:.9}
.seen p{max-width:50ch;margin:24px auto 0;color:var(--pencil)}
.seen .hand{font-family:var(--hand);font-size:clamp(24px,2.4vw,32px);color:var(--red);margin-top:18px}
@media(max-width:900px){
  .hist .grid{grid-template-columns:1fr}
  .pgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .hgrid{grid-template-columns:1fr}
  .chart .stage{aspect-ratio:auto;height:auto;display:flex;flex-direction:column;align-items:center;gap:16px;padding:0 var(--pad)}
  .chart .wheel{position:relative;left:auto;top:auto;transform:none;width:min(420px,86vw)}
  .chart .tag{position:relative;left:auto!important;top:auto!important;right:auto!important}
  .chart .stage{position:relative}
  .chart .horizon{left:2%;right:2%;top:calc(min(420px,86vw) / 2);z-index:2}   /* Bri, 28 Nov: keep the horizon on phones, across the middle of the wheel */
  .chart .horizon .up{top:-24px}.chart .horizon .dn{top:6px}
}
'''+beatcss

MAIN=f'''
<main>
<section class="hfront">
  <div class="wrap">
    <p class="label kicker" style="justify-content:center">What it is ✦ How it works ✦ How it helps</p>
    <h1 style="margin-top:18px">How It Works.</h1>
    <p class="lead">The method to the madness.</p>
    <p class="q">Astrology is a mixture of geometry and algebra, based on your personal geography. Planetary influence comes from the data that's been collected over thousands of years. What we're looking at is the influence of math in motion.</p>
  </div>
</section>

<section class="hist">
  <div class="wrap grid">
    <div class="pics rv">
      <img class="fly" src="/assets/press/newsprint-crumpled.webp" alt="" style="left:2%;top:6%;width:58%">
      <img class="fly" src="/assets/stamps/armillary.webp" alt="An armillary sphere" style="left:30%;top:16%;width:48%;z-index:1">
      SPILLHIST
    </div>
    <div class="rv">
      <p class="label kicker">Then and now ✦ A little history</p>
      <p class="big" style="margin-top:14px">For thousands of years, people have looked to the sky for <em>meaning.</em></p>
      <p class="b">Astrology grew from the belief that life on Earth is connected to the movements and cycles of the cosmos. Today, it continues to offer a symbolic language for self-discovery. Not as a set of rules to live by, but as a way to ask better questions, recognize our patterns, and make more intentional choices.</p>
    </div>
  </div>
</section>

<section class="chart" id="natal-chart">
  <div class="wrap"><div class="sec-h rv"><h2 class="h2">What Is a Natal Chart?</h2><span class="label" style="color:var(--red)"><span class="on-hover">Hover</span><span class="on-touch">Read</span> the notes</span></div></div>
  <div class="stage">
    <div class="horizon"><span class="up">↑ Above the horizon</span><span class="dn">↓ Below the horizon</span></div>
    <div class="wheel"><img src="/assets/press/chart-wheel.webp" alt="A natal chart wheel"></div>
    <div class="tag fly" style="left:6%;top:6%"><b>Snapshot of the sky</b><span>At the exact moment you were born.</span></div>
    <div class="tag fly" style="right:5%;top:10%"><b>Date, time, location</b><span>Your birth details map the Sun, Moon, planets and other significant points from your personal date, time and place of birth.</span></div>
    <div class="tag fly" style="left:4%;top:64%"><b>Day or night</b><span>Whether you were born during the day or at night changes how the planets work together.</span></div>
    <div class="tag fly" style="right:4%;top:66%"><b>The aspects</b><span>Where each planet sits shapes how it communicates with the others, based on how they could see each other in the sky.</span></div>
  </div>
  <p style="text-align:center;margin-top:30px"><a class="btn solid" href="/chart/">Cast my chart →</a></p>
</section>

<section class="parts">
  <img class="deco spin" src="/assets/journal/chrome-star-4.webp" alt="" style="width:46px;left:5%;top:40px">
  <div class="wrap">
    <div class="sec-h rv"><h2 class="h2">Four Parts of a Chart</h2><span class="label">The key</span></div>
    <div class="pgrid">{''.join(f'<div class="part rv"><div class="pic"><img src="{im}" alt=""></div><span class="g">{g}</span><h3>{n}</h3><span class="w">{w}</span><p>{e(t)}</p></div>' for g,n,w,t,im in PARTS)}</div>
  </div>
</section>

<section class="big-q">
  SPILLQ
  <div class="wrap rv">
    <p class="k">The big picture ✦ Your potential, mapped</p>
    <blockquote>Your chart is an ever&#8209;changing <em>conversation.</em></blockquote>
    <p class="sub">Together, these placements create a picture of your potential: your strengths, your challenges, your instincts, and the patterns you may encounter along the way.</p>
  </div>
</section>

<section class="helps">
  <div class="wrap">
    <div class="sec-h rv"><h2 class="h2">How a Reading Can Help</h2><span class="label">From the editor's board</span></div>
    <div class="hgrid">{''.join(f'<div class="clip rv fly"><img class="paper" src="/assets/press/torn-paper-strip.webp" alt=""><span class="n">0{i+1}</span><h3>{e(h)}</h3><p class="one">{e(o)}</p><details><summary>Read more</summary><p>{e(r)}</p></details></div>' for i,(h,o,r) in enumerate(HELP))}</div>
  </div>
  <img class="divide fly" src="/assets/press/newsprint-strip-long.webp" alt="" aria-hidden="true">
</section>

<section class="seen">
  <div class="wrap rv">
    <p class="label" style="color:var(--red)">05 ✦ The part no one expects</p>
    <h2 class="h2" style="margin-top:14px">Being seen changes everything.</h2>
    <p>There's something pretty extraordinary about hearing a truth about yourself spoken by someone else, especially when it's something you've always felt but never quite had the words for.</p>
    <p class="hand">I can't wait for you to experience it.</p>
    <p style="margin-top:26px"><a class="btn solid" href="/draft-book/">Book a reading →</a></p>
  </div>
</section>
'''+news+'\n'+close+'\n</main>\n'
MAIN=MAIN.replace('SPILLHIST',spill('sequins-silver','width:34%;right:0;bottom:0'))
MAIN=MAIN.replace('SPILLQ',spill('sequins-red-pink','width:clamp(240px,25vw,360px);right:calc(50% - min(38vw,490px));top:20%;transform:rotate(-24deg)','hide-sm',' data-gather'))

SCRIPT=r'''
<script>
(function(){
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
'''+ticker+r'''
  var tune=document.getElementById('tune'), mb=document.getElementById('music');
  mb.addEventListener('click',function(){ if(tune.paused){tune.play();mb.setAttribute('aria-pressed','true');mb.textContent='Music ♪';} else {tune.pause();mb.setAttribute('aria-pressed','false');mb.textContent='Music';} });
  /* collage and notes travel in from an outer ring as each section scrolls into view */
  var pcs=[].slice.call(document.querySelectorAll('main .fly'));
  pcs.forEach(function(p){ p.setAttribute('data-base',p.style.transform||''); });
  function measure(){ pcs.forEach(function(p){ p.style.transform=p.getAttribute('data-base'); var o=p.closest('section').getBoundingClientRect(), r=p.getBoundingClientRect();
      var cx=r.left+r.width/2-(o.left+o.width/2), cy=r.top+r.height/2-(o.top+o.height/2), d=Math.hypot(cx,cy)||1;
      p._v=[cx/d*Math.max(220,innerWidth*.18), cy/d*Math.max(150,innerHeight*.18), cx>0?24:-24]; p._y=r.top+r.height/2+scrollY; }); fly(); }
  function fly(){ var vh=innerHeight; pcs.forEach(function(p){ if(!p._v) return; var t=(vh*1.08-(p._y-scrollY))/(vh*.62); t=Math.max(0,Math.min(1,t));
      var m=(reduce||innerWidth<=900||matchMedia("(pointer:coarse)").matches)?0:Math.pow(1-t,2.2), v=p._v; p.style.transform='translate('+(v[0]*m)+'px,'+(v[1]*m)+'px) rotate('+(v[2]*m)+'deg) '+p.getAttribute('data-base'); p.style.opacity=Math.max(0,1-1.6*m); }); }
  addEventListener('scroll',fly,{passive:true}); addEventListener('resize',measure); addEventListener('load',measure); measure();
'''+seqjs+cursor+reveal+'\n})();\n</script>'

CLIPJS='<script>\n/* Bri, 27 Nov 2026: the torn paper keeps its shape. "Read more" just shows the text; the paper only scales with the page. */\n(function(){var cl=[].slice.call(document.querySelectorAll(\'.clip\'));\n  function fit(){cl.forEach(function(c){var d=c.querySelector(\'details\'),w=c.offsetWidth;\n    if(!d||!d.open){c._r=c.offsetHeight/w;} c.style.setProperty(\'--ph\',Math.round(w*(c._r||0.6))+\'px\');});}\n  addEventListener(\'resize\',fit); if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit); fit();\n})();\n</script>\n'
page=('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex, nofollow">\n'
 '<title>How It Works | Ophi by Bri</title>\n<link rel="icon" href="/assets/favicon.png">\n<!-- Bri, 27 Nov 2026: draft How It Works page (was Make It Make Sense) in the new style. Not linked anywhere. -->\n'
 '<style>'+style+CSS+'</style>\n</head>\n<body>\n\n'+header+'\n'+MAIN+'\n'+footer+'\n<div class="draftnote label">Draft How It Works, not live</div>\n'+SCRIPT+CLIPJS+'\n</body>\n</html>\n')
page=page.replace('href="/readings/">How It Works</a>','href="/draft-how/" aria-current="page">How It Works</a>')
open('/home/claude/ophi-site/draft-how/index.html','w').write(page); print(len(page))
