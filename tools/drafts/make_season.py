import re
H=open('/home/claude/ophi-site/draft-home/index.html').read()
style=re.search(r'<style>(.*?)</style>',H,re.S).group(1)
header=re.search(r'(<header class="mast">.*?<audio id="tune"[^>]*></audio>)',H,re.S).group(1)
news=re.search(r'(<section class="news" id="newsletter">.*?</section>)',H,re.S).group(1)
close=re.search(r'(<section class="close">.*?</section>)',H,re.S).group(1)
footer=re.search(r'(<footer>.*?</footer>\n<div class="glow"[^>]*></div>)',H,re.S).group(1)
cursor=re.search(r'(  /\* silver stars turn only while.*?)  /\* reveal \*/',H,re.S).group(1)
reveal=re.search(r'(  /\* reveal \*/.*?)\n\}\)\(\);',H,re.S).group(1)
ticker=re.search(r'(  /\* ticker \*/.*?)  /\* this season:',H,re.S).group(1)

CSS=r'''
/* ================= THIS SEASON (draft) ================= */
.front{position:relative;padding:clamp(40px,6vw,80px) 0 clamp(30px,4vw,50px);text-align:center}
.front .flip{display:flex;align-items:center;justify-content:center;gap:clamp(14px,3vw,40px)}
.front .flip a,.front .year{font-family:var(--label);font-size:clamp(15px,1.4vw,19px);letter-spacing:.18em;text-transform:uppercase;color:var(--ink);text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:7px;-webkit-text-stroke:.35px currentColor}
.front .flip a{transition:color .2s}
.front .flip a:hover{color:var(--red)}
.front .flip a[hidden]{display:none}
.front .month{font-family:var(--title);font-size:clamp(96px,17vw,250px);line-height:.8;letter-spacing:-.045em}
.front .year{display:inline-block;margin-top:18px}
.front .pin{display:inline-flex;margin-bottom:22px}
.front .pin b,.ftag b{font-family:var(--title);font-weight:400;font-size:clamp(18px,1.8vw,22px);background:var(--red);color:var(--ink);padding:6px 12px 4px;border-radius:3px}
.front h1{font-family:var(--title);font-weight:400;font-size:clamp(34px,4.6vw,64px);line-height:1;letter-spacing:-.02em;max-width:18ch;margin:clamp(26px,3vw,40px) auto 0}
.front .sum{max-width:52ch;margin:18px auto 0;color:var(--pencil)}
.front .jump{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:28px}

/* key dates: a line you scroll along */
.dates{position:relative;padding:clamp(40px,6vw,80px) 0}
.sec-h{display:flex;align-items:baseline;justify-content:space-between;gap:20px;border-bottom:1px solid var(--ink);padding-bottom:12px}
.sec-h h2{font-size:clamp(42px,5.6vw,76px)}
.sec-h .label{color:var(--pencil)}
.line{position:relative;display:flex;gap:clamp(18px,2.4vw,34px);overflow-x:auto;scroll-snap-type:x mandatory;padding:44px var(--pad) 26px;scroll-padding-inline:var(--pad);scrollbar-width:thin;scrollbar-color:var(--ink) transparent}
.line::before{content:"";position:absolute;left:0;right:0;top:69px;height:1px;background:var(--ink);min-width:var(--lw,100%)}
.stop{flex:0 0 clamp(210px,21vw,260px);scroll-snap-align:start;position:relative}
.stop .d{font-family:var(--title);font-size:clamp(34px,3.4vw,46px);line-height:1;background:var(--paper);display:inline-block;padding-right:10px;position:relative;z-index:1}
.stop .dot{position:absolute;left:0;top:19px;width:11px;height:11px;border-radius:50%;background:var(--ink);display:none}
.stop .ev{display:inline-block;margin-top:16px;font-family:var(--label);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;background:var(--red);color:var(--ink);padding:6px 9px;line-height:1.35}
.stop p{font-size:13px;line-height:1.5;color:var(--pencil);margin-top:10px}
.stop .tm{font-family:var(--hand);font-size:18px;line-height:1.1;color:#2b2927;display:block;margin-top:8px}
.stop .d{display:block;width:max-content}
.dates .tz{margin-top:4px;color:var(--gray)}

/* the collective reading: one line per idea, open for the rest */
.story{position:relative;padding:clamp(40px,6vw,90px) 0}
.story .grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:clamp(30px,5vw,80px);align-items:start;margin-top:clamp(26px,3vw,40px)}
.story .aside{position:sticky;top:30px}
.story .aside .kick{font-family:var(--title);font-size:clamp(30px,3vw,42px);line-height:1.02;letter-spacing:-.015em}
.story .aside .what{margin-top:18px;color:var(--pencil);font-size:14px}
.story .aside img{width:min(300px,80%);margin-top:30px}
.story .aside img.mart{display:block;width:min(280px,78%);margin-top:40px;opacity:.9}
.lead{margin-bottom:26px}
.lead .lq{font-family:var(--title);font-size:clamp(28px,3vw,42px);line-height:1.04;letter-spacing:-.015em}
.lead .la{font-family:var(--label);font-size:clamp(14px,1.3vw,17px);letter-spacing:.06em;color:var(--pencil);margin-top:12px}
.beats{list-style:none;border-top:1px solid var(--ink)}
.beat{border-bottom:1px solid rgba(22,19,16,.3)}
.beat button{all:unset;cursor:pointer;display:grid;grid-template-columns:auto 1fr auto;gap:18px;align-items:baseline;width:100%;padding:20px 0;box-sizing:border-box}
.beat .n{font-family:var(--label);font-size:11px;letter-spacing:.14em;color:var(--red)}
.beat .h{font-family:var(--title);font-size:clamp(22px,2.2vw,30px);line-height:1.08;letter-spacing:-.01em;transition:color .2s}
.beat .pm{font-family:var(--title);font-size:28px;line-height:1;transition:transform .35s var(--ease)}
.beat button:hover .h{color:var(--red)}
.beat[open-b] .pm{transform:rotate(45deg)}
.beat .more{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s var(--ease)}
.beat[open-b] .more{grid-template-rows:1fr}
.beat .more > div{overflow:hidden}
.beat .more p{padding:0 0 22px 46px;color:var(--pencil);max-width:62ch}
.beat .q{font-family:var(--hand);font-size:24px;color:#2b2927;padding:0 0 22px 46px;display:block}

/* rising signs */
.rising{position:relative;padding:clamp(40px,6vw,90px) 0}
.signs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(26px,3vw,46px) clamp(16px,2.4vw,34px);margin-top:clamp(30px,4vw,54px)}
.signs button{all:unset;cursor:pointer;display:flex;flex-direction:column;gap:10px}
.signs .q{position:relative;aspect-ratio:1/1;display:flex;align-items:center;justify-content:center;transition:transform .5s var(--ease)}
.signs .q img.quote{width:100%;height:100%;object-fit:contain}
.signs button:hover .q,.signs button:focus-visible .q{transform:scale(1.05) rotate(var(--r,-2deg))}
.signs button:nth-child(even){--r:2deg}
.signs .sign{display:flex;justify-content:space-between;align-items:center;border-top:1px solid var(--ink);padding-top:8px}
.orb{display:inline-block;width:16px;height:16px;border-radius:50%;margin-right:8px;vertical-align:middle;filter:blur(.4px);background:radial-gradient(circle at 40% 38%,#fff8 0 18%,var(--el) 46%,transparent 72%)}
.signs h3 .nm{background:var(--el);padding:3px 8px 1px;border-radius:2px}
.signs .archetype{font-family:var(--label);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--pencil)}
.read .ftag b{background:var(--el)}
.el-fire{--el:#ef5334}.el-earth{--el:#6f8c5b}.el-air{--el:#a993d8}.el-water{--el:#4f7fb0}
.signs h3{font-family:var(--title);font-weight:400;font-size:clamp(22px,2vw,28px);line-height:1;transition:color .25s}
.signs button:hover h3{color:var(--red)}
.signs .teaser{font-size:12.5px;line-height:1.4;color:var(--pencil)}

/* the reading opens as a sheet */
.sheet-wrap{position:fixed;inset:0;z-index:9000;display:none;background:rgba(22,19,16,.55);backdrop-filter:blur(3px);overflow-y:auto;padding:clamp(14px,4vw,60px) clamp(10px,3vw,40px)}
.sheet-wrap.on{display:block}
.read{position:relative;max-width:1080px;margin:0 auto;background:var(--paper) url(/assets/press/paper.webp) 0 0/1280px auto repeat;padding:clamp(28px,5vw,64px);box-shadow:0 30px 80px rgba(0,0,0,.4);animation:rise .5s var(--ease)}
@keyframes rise{from{transform:translateY(30px);opacity:0}}
.read .x{position:absolute;right:18px;top:16px;all:unset;cursor:pointer;font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase;padding:8px 10px;border:1.5px solid var(--ink)}
.read .x{position:absolute;right:18px;top:16px}
.read .x:hover{background:var(--ink);color:var(--paper)}
.read .top{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:clamp(24px,4vw,60px);align-items:stretch}
.read .ftag{display:inline-flex;margin-bottom:16px}
.read h2{font-size:clamp(46px,6vw,86px)}
.read h3{font-family:var(--title);font-weight:400;font-size:clamp(22px,2.2vw,30px);line-height:1.1;margin-top:16px;max-width:24ch}
.read .body{columns:2 220px;column-gap:clamp(22px,2.6vw,36px);column-rule:1px solid rgba(22,19,16,.25);margin-top:26px;text-align:justify;hyphens:auto}
.read .body p{color:var(--pencil);margin-bottom:14px;font-size:13.5px}
.read .body p:first-child::first-letter{font-family:var(--title);float:left;font-size:4.4em;line-height:.8;padding:6px 8px 0 0;color:var(--ink)}
.read .art{display:flex;justify-content:center;align-items:center}
.read .archetype{font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--pencil);margin:-6px 0 8px}
.read .art img{max-width:100%;max-height:520px}
.read .nav{display:flex;justify-content:space-between;margin-top:30px;border-top:1px solid var(--ink);padding-top:16px}
.read .nav button{all:unset;cursor:pointer;font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase}
.read .nav button:hover{color:var(--red)}

/* closing thought */
.final{position:relative;padding:clamp(50px,7vw,100px) 0;text-align:center}
.final h2{font-size:clamp(40px,5vw,72px)}
.final #c-body{font-family:var(--title);font-size:clamp(22px,2.4vw,32px);line-height:1.2;letter-spacing:-.01em;max-width:30ch;margin:26px auto 0}
.final .by{font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase;margin-top:26px;color:var(--pencil)}

@media(max-width:900px){
  .story .grid{grid-template-columns:1fr}.story .aside{position:static}
  .signs{grid-template-columns:repeat(3,minmax(0,1fr))}
  .read .top{grid-template-columns:1fr}.read .art{order:-1}.read .art img{max-height:340px}
}
@media(max-width:560px){
  .front .month{font-size:21vw}
  .front .flip{gap:8px}
  .front .flip a{font-size:12px;letter-spacing:.1em}
  .signs{grid-template-columns:repeat(2,minmax(0,1fr))}
  .beat .more p,.beat .q{padding-left:0}
}
'''

MAIN=r'''
<main>
<section class="front">
  <img class="deco spin" src="/assets/journal/chrome-star-1.webp" alt="" style="width:60px;left:7%;top:58%">
  <div class="wrap">
    <div class="pin"><b id="f-tag">In the sky right now</b></div>
    <div class="flip"><a id="prev" href="#">← <span></span></a><div class="month" id="f-month"></div><a id="next" href="#"><span></span> →</a></div>
    <div><span class="year" id="f-year"></span></div>
    <h1 id="f-title"></h1>
    <p class="sum" id="f-sum"></p>
    <div class="jump"><a class="btn solid" href="#rising">Find your rising →</a><a class="btn" href="#story">The collective reading</a></div>
  </div>
</section>

<section class="dates" id="dates">
  <div class="wrap"><div class="sec-h rv"><h2 class="h2">Key Dates</h2><span class="label">Scroll →</span></div></div>
  <div class="line" id="line"></div>
  <div class="wrap"><p class="tz label" style="text-align:center">All times Pacific (Los Angeles)</p></div>
</section>

<section class="story" id="story">
  <div class="wrap">
    <div class="sec-h rv"><h2 class="h2">The Collective Reading</h2><span class="label" style="color:var(--red)">Click on a topic</span></div>
    <div class="grid">
      <div class="aside rv"><p class="label kicker">What's going on</p><p class="kick" id="s-what" style="margin-top:14px"></p><p class="what" id="s-when"></p><img alt="" id="s-art" hidden></div>
      <div><div class="lead" id="s-lead"></div><ol class="beats" id="beats"></ol></div>
    </div>
  </div>
</section>

<section class="rising" id="rising">
  <img class="deco hide-sm" src="/assets/press/confetti-star-3.webp" alt="" style="width:clamp(44px,4.6vw,66px);left:3%;top:40px;transform:rotate(-12deg)">
  <img class="deco hide-sm" src="/assets/press/confetti-star-5.webp" alt="" style="width:clamp(36px,3.6vw,52px);left:5%;bottom:8%;transform:rotate(14deg)">
  <img class="deco hide-sm" src="/assets/press/confetti-star-8.webp" alt="" style="width:clamp(40px,4vw,58px);right:4%;bottom:14%">
  <div class="wrap">
    <div class="sec-h rv"><h2 class="h2">By Your Rising</h2><span class="label">Your monthly forecast</span></div>
    <div class="signs" id="signs"></div>
    <p style="text-align:center;margin-top:40px"><a class="ix-news" href="/chart/" style="margin-left:0">Don't know your rising? Cast your chart <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></p>
  </div>
</section>

<section class="final" id="final">
  <img class="deco spin" src="/assets/journal/chrome-star-4.webp" alt="" style="width:50px;right:12%;bottom:18%">
  <div class="wrap rv"><p class="label kicker" style="justify-content:center">The takeaway</p><h2 class="h2" id="c-title" style="margin-top:12px"></h2><p id="c-body"></p><p class="by" id="c-by"></p></div>
</section>
'''+news+'\n'+close+'\n</main>\n'

SCRIPT=r'''
<script src="/assets/season-data.js"></script>
<script>
(function(){
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function rich(s){return esc(s).replace(/\*([^*]+)\*/g,'<em>$1</em>')}
  function plain(s){return String(s||'').replace(/\*/g,'')}
'''+ticker+r'''
  /* music */
  var tune=document.getElementById('tune'), mb=document.getElementById('music');
  mb.addEventListener('click',function(){ if(tune.paused){tune.play();mb.setAttribute('aria-pressed','true');mb.textContent='Music ♪';} else {tune.pause();mb.setAttribute('aria-pressed','false');mb.textContent='Music';} });

  /* which month: the one open in Los Angeles (12 hours early); ?m= for others; drafts can look ahead */
  var D=window.OPHI_SEASON||{}, MON='January February March April May June July August September October November December'.split(' ');
  var open; try{var y,m;new Intl.DateTimeFormat('en-CA',{timeZone:'America/Los_Angeles',year:'numeric',month:'2-digit'}).formatToParts(new Date(Date.now()+12*3600e3)).forEach(function(p){if(p.type==='year')y=p.value;if(p.type==='month')m=p.value});open=y+'-'+m}catch(e){}
  var ready=Object.keys(D).filter(function(k){return D[k].post&&D[k].post.ready}).sort();
  var peek=/^(preview\.|localhost|127\.)/.test(location.hostname);
  var allowed=ready.filter(function(k){return k<=open||peek});
  var asked=(location.search.match(/[?&]m=(\d{4}-\d{2})/)||[])[1];
  var key=(asked&&allowed.indexOf(asked)>=0)?asked:(allowed.filter(function(k){return k<=open}).pop()||allowed[0]);
  var M=D[key]||{}, P=M.post||{}, mi=+key.slice(5)-1, yr=key.slice(0,4);
  document.title=MON[mi]+' '+yr+' | This Season | Ophi by Bri';
  document.getElementById('f-month').textContent=MON[mi];
  document.getElementById('f-year').textContent=yr;
  document.getElementById('f-tag').textContent=key===open?'In the sky right now':(key<open?'Looking back':'Coming up');
  document.getElementById('f-title').innerHTML=rich(P.title);
  document.getElementById('f-sum').textContent=plain(P.summary||'');
  var i=allowed.indexOf(key);
  [['prev',allowed[i-1]],['next',allowed[i+1]]].forEach(function(a){var el=document.getElementById(a[0]); if(!a[1]){el.hidden=true;return;}
    el.href='?m='+a[1]; el.querySelector('span').textContent=MON[+a[1].slice(5)-1].slice(0,3);});

  /* this month's own graphics (post.press in season-data.js): each month is designed on its own */
  (P.press||[]).forEach(function(it){ var host={front:'.front',story:'#story',aside:'.story .aside',rising:'#rising',final:'#final'}[it.at]; host=host&&document.querySelector(host); if(!host) return;
    var el;
    if(it.spill){ el=document.createElement('div'); el.className='deco spill hide-sm'; if(it.gather) el.setAttribute('data-gather',''); el.setAttribute('aria-hidden','true');
      el.style.cssText='aspect-ratio:'+it.spill.ar+';'+(it.style||'');
      el.innerHTML=it.spill.p.map(function(q){return '<img src="'+q[0]+'" alt="" style="left:'+q[1]+'%;top:'+q[2]+'%;width:'+q[3]+'%">'}).join(''); }
    else { el=document.createElement('img'); el.src=it.img; el.alt=it.alt||''; if(!it.alt) el.setAttribute('aria-hidden','true');
      if(it.at==='aside'){ el.className='mart'+(it.fly?' fly':''); } else { el.className='deco hide-sm'+(it.fly?' fly':''); el.style.cssText=it.style||''; } }
    if(it.at==='aside') host.appendChild(el); else host.insertBefore(el,host.firstChild); });

  /* key dates */
  var html='';
  (P.dates||[]).forEach(function(d){ var t=String(d.text||''), c=(function(){var dep=0;for(var j=0;j<t.length;j++){var ch=t[j];if(ch==='(')dep++;else if(ch===')')dep--;else if(ch===':'&&dep===0)return j;}return -1;})(), ev=c>0?t.slice(0,c):t, rest=c>0?t.slice(c+1).trim():'';
    var tm=(ev.match(/\(([^)]*\d[^)]*)\)\s*$/)||[])[1]; if(tm) ev=ev.replace(/\s*\([^)]*\)\s*$/,'');
    html+='<div class="stop rv"><span class="d">'+esc(d.date)+'</span><span class="ev">'+esc(ev)+'</span>'+(tm?'<span class="tm">'+esc(tm)+'</span>':'')+'<p>'+esc(rest)+'</p></div>'; });   /* Bri, 28 Nov: time under the red label, so every label lines up */
  document.getElementById('line').innerHTML=html;
  function lw(){var l=document.getElementById('line');l.style.setProperty('--lw',l.scrollWidth+'px');} addEventListener('resize',lw); setTimeout(lw,50);

  /* the collective reading, one idea per line */
  document.getElementById('s-what').textContent=plain(P.what||'');
  document.getElementById('s-when').textContent=plain(P.when||'');
  var paras=String(P.body||'').split(/\n\s*\n/).map(function(x){return x.trim()}).filter(Boolean), beats=[], cur=null;
  paras.forEach(function(p){ if(/^##\s/.test(p)||/^\[\[.*\]\]$/.test(p)) return;
    if(/^~\s/.test(p)){ if(cur) cur.q=p.replace(/^~\s*/,''); return; }
    var m=p.match(/^(.+?[.?!])(\s|$)([\s\S]*)$/); cur={h:m?m[1]:p, rest:m?m[3].trim():''}; beats.push(cur); });
  /* Bri, 27 Nov: a short opening (a question and a quick answer) is the overarching idea, not a topic */
  if(beats[0] && beats[0].rest.length<80){ var o=beats.shift(); document.getElementById('s-lead').innerHTML='<p class="lq">'+rich(o.h)+'</p>'+(o.rest?'<p class="la">'+rich(o.rest)+'</p>':''); }
  if(P.storyArt){ var sa=document.getElementById('s-art'); sa.src='/assets/season/'+key+'/'+P.storyArt; sa.hidden=false; }
  document.getElementById('beats').innerHTML=beats.map(function(b,n){return '<li class="beat rv"><button type="button" aria-expanded="false"><span class="n">'+('0'+(n+1)).slice(-2)+'</span><span class="h">'+rich(b.h)+'</span><span class="pm" aria-hidden="true">+</span></button><div class="more"><div>'+(b.rest?'<p>'+rich(b.rest)+'</p>':'')+(b.q?'<span class="q">'+esc(b.q)+'</span>':'')+'</div></div></li>';}).join('');
  document.querySelectorAll('.beat button').forEach(function(b){ b.addEventListener('click',function(){ var li=b.parentNode, on=li.hasAttribute('open-b'); if(on) li.removeAttribute('open-b'); else li.setAttribute('open-b',''); b.setAttribute('aria-expanded',!on); }); });

  /* rising signs */
  var SIGNS='aries taurus gemini cancer leo virgo libra scorpio sagittarius capricorn aquarius pisces'.split(' ');
  var NAMES='Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split(' ');
  var EL=['fire','earth','air','water'], ELN={fire:'Fire',earth:'Earth',air:'Air',water:'Water'};
  function orb(i){var e=EL[i%4];return '<span class="orb" title="'+ELN[e]+' sign" aria-label="'+ELN[e]+' sign"></span>';}
  var ARCH=['The Initiator','The Stabilizer','The Communicator','The Homemaker','The Performer','The Refiner','The Harmonizer','The Deep Diver','The Explorer','The Accomplisher','The Change Maker','The Dreamer'];
  var NB=[[689,717,16,33,66,36,1],[685,642,28,32,52,44,2],[666,637,18,35,68,33,3],[760,708,15,27,53,52,4],[865,795,28,26,50,50,5],[670,900,22,37,57,49,6],[731,724,29,31,56,54,7],[656,753,24,24,66,40,8],[843,900,14,34,64,44,9],[900,890,15,34,60,44,10],[900,791,23,12,70,64,15],[900,684,27,36,54,46,12]];
  function art(s,i){ var c=(M.signs||{})[s]||{}, q=c.quote||{};
    if(q.img) return '<img class="quote" src="/assets/season/'+key+'/'+esc(q.img)+'" alt="'+esc(plain(q.text))+'" loading="lazy">';
    if(c.note){ var n=NB[i], no=('0'+n[6]).slice(-2);
      return '<div class="pad" style="--ar:'+n[0]+'/'+n[1]+';width:'+Math.min(100,100*n[0]/n[1])+'%"><img src="/assets/notes/note-'+no+'.webp" alt="" loading="lazy"><div class="in" style="left:'+n[2]+'%;top:'+n[3]+'%;width:'+n[4]+'%;height:'+n[5]+'%"><span class="k">Remember</span><span class="t">'+esc(c.note)+'</span></div></div>'; }
    return ''; }
  document.getElementById('signs').innerHTML=SIGNS.map(function(s,i){ var c=(M.signs||{})[s]||{};
    return '<button type="button" id="'+s+'" data-i="'+i+'" class="rv"><div class="q">'+art(s,i)+'</div><div class="sign el-'+EL[i%4]+'"><h3><span class="nm">'+NAMES[i]+'</span></h3><span class="label">Rising →</span></div><span class="archetype">'+EL[i%4].replace(/^./,function(c){return c.toUpperCase()})+' ✦ '+ARCH[i]+'</span>'+(c.teaser?'<p class="teaser">'+esc(plain(c.teaser))+'</p>':'')+'</button>'; }).join('');
  function fit(){ document.querySelectorAll('.pad .in').forEach(function(box){ var t=box.querySelector('.t'), fs=26; t.style.fontSize=fs+'px';
    while(fs>10 && (box.scrollHeight>box.clientHeight+1 || t.scrollWidth>box.clientWidth+1)){ fs-=1; t.style.fontSize=fs+'px'; } }); }
  addEventListener('load',fit); addEventListener('resize',fit); document.fonts&&document.fonts.ready.then(fit);

  /* the reading opens as a sheet over the page */
  var wrap=document.createElement('div'); wrap.className='sheet-wrap'; wrap.setAttribute('role','dialog'); wrap.setAttribute('aria-modal','true'); document.body.appendChild(wrap);
  var last=null;
  function openSign(i){ var s=SIGNS[i], c=(M.signs||{})[s]||{}, ps=String(c.body||'').split(/\n\s*\n/).filter(Boolean);
    wrap.innerHTML='<article class="read"><button class="x" type="button">Close ✕</button><div class="top"><div><div class="ftag el-'+EL[i%4]+'"><b>'+NAMES[i]+' Rising</b></div><p class="archetype">'+ARCH[i]+'</p><h2 class="h2">'+MON[mi]+'</h2><h3>'+rich(c.title||c.teaser||'')+'</h3>'+
      '<div class="body">'+ps.map(function(p){return '<p>'+rich(p.trim())+'</p>'}).join('')+'</div></div><div class="art">'+art(s,i)+'</div></div>'+
      '<div class="nav"><button type="button" data-go="'+((i+11)%12)+'">← '+NAMES[(i+11)%12]+'</button><button type="button" data-go="'+((i+1)%12)+'">'+NAMES[(i+1)%12]+' →</button></div></article>';
    wrap.classList.add('on'); document.documentElement.style.overflow='hidden'; wrap.scrollTop=0; fit();
    wrap.querySelector('.x').focus(); history.replaceState(null,'','#'+s);
    wrap.querySelector('.x').onclick=closeSign;
    wrap.querySelectorAll('[data-go]').forEach(function(b){b.onclick=function(){openSign(+b.getAttribute('data-go'))}}); }
  function closeSign(){ wrap.classList.remove('on'); document.documentElement.style.overflow=''; history.replaceState(null,'',location.pathname+location.search); if(last) last.focus(); }
  wrap.addEventListener('click',function(e){ if(e.target===wrap) closeSign(); });
  addEventListener('keydown',function(e){ if(e.key==='Escape'&&wrap.classList.contains('on')) closeSign(); });
  document.querySelectorAll('#signs button').forEach(function(b){ b.addEventListener('click',function(){ last=b; openSign(+b.getAttribute('data-i')); }); });
  var h=location.hash.slice(1); if(SIGNS.indexOf(h)>=0) setTimeout(function(){ openSign(SIGNS.indexOf(h)); },60);

  /* graphics travel in from an outer ring (Bri, 27 Nov) */
  var pcs=[].slice.call(document.querySelectorAll('main .fly'));
  function measure(){ pcs.forEach(function(p){ p.style.transform=''; var o=p.closest('section').getBoundingClientRect(), r=p.getBoundingClientRect();
      var cx=r.left+r.width/2-(o.left+o.width/2), cy=r.top+r.height/2-(o.top+o.height/2), d=Math.hypot(cx,cy)||1;
      p._v=[cx/d*Math.max(210,innerWidth*.17), cy/d*Math.max(140,innerHeight*.18), cx>0?30:-30]; p._y=r.top+r.height/2+scrollY; }); fly(); }
  function fly(){ var vh=innerHeight; pcs.forEach(function(p){ if(!p._v) return; var t=(vh*1.08-(p._y-scrollY))/(vh*.62); t=Math.max(0,Math.min(1,t));
      var m=(reduce||innerWidth<=900||matchMedia("(pointer:coarse)").matches)?0:Math.pow(1-t,2.2), v=p._v; p.style.transform='translate('+(v[0]*m)+'px,'+(v[1]*m)+'px) rotate('+(v[2]*m)+'deg)'; p.style.opacity=Math.max(0,1-1.6*m); }); }
  addEventListener('scroll',fly,{passive:true}); addEventListener('resize',measure); addEventListener('load',measure); measure();
  /* closing thought */
  var C=M.closing||{};
  document.getElementById('c-title').innerHTML=rich(C.title||('A final thought for *'+MON[mi]+'*'));
  document.getElementById('c-body').innerHTML=rich(String(C.body||P.takeaway||'').replace(/\n\s*\n/g,' '));
  document.getElementById('c-by').textContent='By Bri Godard ✦ '+MON[mi]+' 1, '+yr;
'''+cursor+reveal+'\n})();\n</script>'

page=('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex, nofollow">\n'
 '<title>This Season | Ophi by Bri</title>\n<link rel="icon" href="/assets/favicon.png">\n<!-- Bri, 27 Nov 2026: draft This Season page in the new homepage style. Not linked anywhere. -->\n'
 '<style>'+style+CSS+'</style>\n</head>\n<body>\n\n'+header+'\n'+MAIN+'\n'+footer+'\n<div class="draftnote label">Draft This Season, not live</div>\n'+SCRIPT+'\n</body>\n</html>\n')
page=page.replace('href="/this-season/">This Season</a>','href="/draft-season/" aria-current="page">This Season</a>')
open('/home/claude/ophi-site/draft-season/index.html','w').write(page)
print(len(page))
