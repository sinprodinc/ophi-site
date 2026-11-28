"""Bri, 28 Nov 2026: the About page (/about/), in the new style.

Three beats: About Bri (her own words from the old homepage, verbatim), Follow along (Instagram, LinkedIn),
and The Serpent Bearer (what Ophiuchus is and why Ophi is named after it), then the newsletter and closing band.
Header, newsletter, closing band, footer and the shared scripts are taken from draft-home so the pages stay alike.
Run: python3 tools/drafts/make_about.py && python3 build.py
"""
import re, os, sys, html as H_
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spill import spill
ROOT = '/home/claude/ophi-site/'
H = open(ROOT + 'draft-home/index.html').read()
style = re.search(r'<style>(.*?)</style>', H, re.S).group(1)
header = re.search(r'(<header class="mast">.*?<audio id="tune"[^>]*></audio>)', H, re.S).group(1)
news = re.search(r'(<section class="news" id="newsletter">.*?</section>)', H, re.S).group(1)
close = re.search(r'(<section class="close">.*?</section>)', H, re.S).group(1)
footer = re.search(r'(<footer>.*?</footer>\n<div class="glow"[^>]*></div>)', H, re.S).group(1)
cursor = re.search(r'(  /\* silver stars turn only while.*?)  /\* reveal \*/', H, re.S).group(1)
reveal = re.search(r'(  /\* reveal \*/.*?)\n\}\)\(\);', H, re.S).group(1)
ticker = re.search(r'(  /\* ticker \*/.*?)  /\* this season:', H, re.S).group(1)
seqjs = re.search(r'(  /\* Bri, 27 Nov: sequins drift apart.*?go\(\); \}\);\n)', H, re.S).group(1)
cursor = cursor.replace(seqjs, '')   # the sequin script is added once, below (it was in both pieces)
e = H_.escape

IG = 'https://www.instagram.com/brigodard/'
LI = 'https://www.linkedin.com/in/bri-godard-15874915a/'

# Bri's own words (old homepage "About Bri" and "Why Ophi?"), word for word
BRI = ["I've been a creative, a curious mind, and a jack-of-all-trades for as long as I can remember. Typical Gemini. I've always had my hands in many creative pots, chasing one idea, vision, or fascination after another.",
       "But astrology has been a constant. From the glow-in-the-dark stars tacked on my bedroom ceiling to years of studying this beautifully intricate and ancient science, the cosmos has been asking for my attention for quite some time.",
       "I care about astrology deeply, and every day it changes my life in some way. I just want to share the abundance with those who are open enough to get curious with me."]
WHY = "While it doesn't belong to astrology's traditional 12 zodiac, it's still a constellation along the Sun's path. This is also a reminder to look beyond what we know."   # Bri, 28 Nov 2026, word for word

# Claude's draft for the Ophiuchus story (for Bri to edit): number, title, body, closing line
BEATS = [
 ('01', 'The thirteenth.', "The Sun passes through Ophiuchus every year, from about November 29 to December 18, between Scorpius and Sagittarius. It never made the zodiac. Ancient astrologers split the sky into twelve equal signs, and a thirteenth didn't fit.", 'Left out, never gone.'),
 ('02', 'The healer.', "In Greek myth, Ophiuchus is Asclepius, a healer who learned his craft from a snake. He got so good he brought the dead back to life. Zeus struck him down for it, then placed him in the stars, serpent in hand.", 'Too good at his job.'),
 ('03', 'The symbol.', "His staff, a single snake wrapped around a rod, is still the symbol of medicine. You've probably seen it on an ambulance this week.", 'Part of our everyday.'),
 ('04', 'Why Ophi.', WHY, 'This is Ophi by Bri.'),
]

CSS = r'''
/* ================= ABOUT (Bri, 28 Nov 2026) ================= */
.fly{will-change:transform}
.sec-h{display:flex;align-items:baseline;justify-content:space-between;gap:20px;border-bottom:1px solid var(--ink);padding-bottom:12px}
.sec-h h2{font-size:clamp(42px,5.6vw,76px)}
.sec-h .label{color:var(--pencil)}

/* 1. About Bri */
.abri{position:relative;padding:clamp(50px,7vw,100px) 0 clamp(50px,7vw,90px);overflow:hidden}
.abri .grid{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(34px,6vw,96px);align-items:center}
.abri .pics{position:relative;aspect-ratio:4/5}
.abri .pics > img{position:absolute;height:auto}
.abri .gem{position:absolute;left:-22%;top:-5%;width:52%;z-index:3;pointer-events:none}
/* Bri, 28 Nov: Gemini on top of the photo, turned slightly clockwise, clear of her face, floating a little */
.abri .gem img{width:100%;height:auto;transform:rotate(45deg);animation:gemf 11s ease-in-out infinite}
@keyframes gemf{0%,100%{transform:rotate(45deg) translate(0,0)}33%{transform:rotate(48deg) translate(3%,4%)}66%{transform:rotate(42deg) translate(-3%,2%)}}
@media (prefers-reduced-motion:reduce){.abri .gem img{animation:none}}
.abri .print{position:absolute;left:12%;top:8%;width:68%;transform:rotate(-3deg);transition:transform .6s var(--ease);z-index:2}
.abri .print:hover{transform:rotate(-1deg) scale(1.03)}
.abri .print img.ph{width:100%;height:auto;aspect-ratio:880/1100;object-fit:cover;filter:grayscale(1) contrast(1.05);border:10px solid var(--card);box-shadow:0 18px 30px -16px rgba(22,19,16,.45)}
.abri .print .clip{position:absolute;width:24%;left:38%;top:-11%;z-index:3}
.abri .note{position:absolute;right:0;bottom:6%;width:44%;z-index:4;transform:rotate(5deg);transition:transform .5s var(--ease)}
.abri .note:hover{transform:rotate(1deg) translateY(-6px)}
.abri .note img{width:100%;height:auto}
.abri .note span{position:absolute;left:18%;right:10%;top:44%;font-family:var(--hand);color:var(--red);font-size:clamp(20px,2.2vw,30px);line-height:1;transform:rotate(-4deg)}
.abri .note .pin{position:absolute;width:22%;left:6%;top:6%}
.abri h1{font-family:var(--title);font-weight:400;font-size:clamp(76px,11vw,168px);line-height:.85;letter-spacing:-.04em;margin-top:16px}
.abri h1 .bri{position:relative;display:inline-block}
/* Bri, 28 Nov: the moon pans in, then floats around "Bri." (no spinning) */
.abri h1 .moonf{position:absolute;width:.46em;left:100%;top:-.2em;margin-left:-.06em;pointer-events:none;z-index:0}
.abri h1 .moonf img{width:100%;height:auto;animation:moonhover 9s ease-in-out infinite}
@keyframes moonhover{0%,100%{transform:translate(0,0) rotate(-6deg)}25%{transform:translate(.06em,.07em) rotate(2deg)}50%{transform:translate(-.03em,.12em) rotate(6deg)}75%{transform:translate(-.07em,.03em) rotate(-2deg)}}
@media (prefers-reduced-motion:reduce){.abri h1 .moonf img{animation:none}}
.abri .lede{font-family:var(--title);font-size:clamp(24px,2.5vw,34px);line-height:1.12;margin-top:26px;max-width:24ch;text-wrap:balance}
.abri .lede em{font-style:normal;background:linear-gradient(transparent 58%,rgba(239,83,52,.55) 58%,rgba(239,83,52,.55) 90%,transparent 90%)}
.abri p.b{color:var(--pencil);margin-top:16px;max-width:50ch}
.abri p.drop .cap{float:left;font-family:var(--title);font-size:4.6em;line-height:.8;margin:.06em .1em 0 0;color:var(--ink)}   /* Bri, 28 Nov: article-style drop cap */
.abri .sign{font-family:var(--hand);color:#2b2927;font-size:clamp(26px,2.6vw,36px);margin-top:22px}
.lace-strip{display:block;width:min(70vw,640px);height:auto;margin:0 auto;opacity:.7}

/* 2. Follow along */
.follow{position:relative;padding:clamp(60px,8vw,120px) 0;text-align:center;overflow:hidden}
.follow .handle{display:inline-block;font-family:var(--title);font-weight:400;font-size:clamp(58px,11.5vw,176px);line-height:.9;letter-spacing:-.035em;text-decoration:none;margin-top:18px;white-space:nowrap}
.follow .handle{position:relative}
.follow .handle .spark{position:absolute;width:.84em;height:auto;left:-.78em;top:-.5em;transform:rotate(-12deg);pointer-events:none;animation:sparkb 5s ease-in-out infinite}
@keyframes sparkb{50%{transform:rotate(-6deg) translate(-.03em,-.06em)}}
@media (prefers-reduced-motion:reduce){.follow .handle .spark{animation:none}}
.follow .handle i{display:inline-block;font-style:normal;transition:transform .45s var(--ease),color .3s}
.follow .handle:hover i,.follow .handle:focus-visible i{transform:translateY(-.08em) rotate(var(--t,-4deg));color:var(--red)}
.follow .handle:hover i:nth-child(odd){--t:4deg}
.follow .handle i{transition-delay:calc(var(--n) * 28ms)}
.follow .sub{max-width:40ch;margin:20px auto 0;color:var(--pencil)}
.follow .row{display:flex;justify-content:center;flex-wrap:wrap;gap:14px;margin-top:30px}
.follow .btn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8}

/* 3. The Serpent Bearer */
.serpent{position:relative;padding:clamp(60px,8vw,110px) 0 clamp(40px,5vw,70px)}
.sgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(34px,6vw,90px);margin-top:clamp(36px,5vw,60px);align-items:start}
.splate{position:sticky;top:clamp(30px,8vh,90px)}
.splate .print{position:relative;transform:rotate(-2deg);transition:transform .6s var(--ease)}
.splate .print:hover{transform:rotate(0) scale(1.02)}
.splate .print img.pl{width:100%;height:auto;border:10px solid var(--card);box-shadow:0 18px 30px -16px rgba(22,19,16,.45)}
.splate .print .tp{position:absolute;width:28%;left:36%;top:-7%;transform:rotate(-4deg)}
.splate .print.eng{transform:none;width:min(78%,420px);margin:0 auto}
.splate .print.eng:hover{transform:translateY(-8px) rotate(1deg)}
.splate .print.eng img.pl{border:0;box-shadow:none;filter:drop-shadow(0 16px 22px rgba(22,19,16,.18))}
.splate .cap{display:flex;justify-content:space-between;gap:12px;margin-top:20px}
.splate .cap .label{color:var(--pencil)}
.now{display:inline-flex;align-items:center;gap:10px;margin-top:24px;padding:11px 16px 10px;border:1.5px solid var(--ink);font-family:var(--label);font-size:11px;letter-spacing:.12em;text-transform:uppercase;background:var(--ink);color:#fffdf8}
.now .dot{width:9px;height:9px;border-radius:50%;background:var(--red);flex:none}
.now.live .dot{animation:pulse 1.6s ease-in-out infinite}
@keyframes pulse{50%{transform:scale(1.7);opacity:.35}}
.beats-s{list-style:none;display:flex;flex-direction:column;gap:clamp(70px,13vh,150px);padding:clamp(10px,4vh,50px) 0 clamp(30px,10vh,110px)}
.beat-s{position:relative;transition:opacity .6s var(--ease)}
.beat-s .n{display:inline-block;font-family:var(--label);font-size:12px;letter-spacing:.16em;color:var(--ink);background:var(--red);padding:4px 8px 3px}
.beat-s h3{font-family:var(--title);font-weight:400;font-size:clamp(44px,5vw,72px);line-height:.92;letter-spacing:-.025em;margin-top:8px}
.beat-s p{margin-top:16px;color:var(--pencil);max-width:46ch}
.beat-s .end{font-family:var(--title);font-size:clamp(20px,1.9vw,26px);color:var(--ink);margin-top:14px}
.beat-s .end.sign-red{font-family:var(--hand);color:var(--red);font-size:clamp(28px,2.8vw,38px)}  /* Bri, 28 Nov: coral sign-off */
.beat-s .end.hand{font-family:var(--hand);color:#2b2927;font-size:clamp(26px,2.6vw,34px)}
@media (min-width:901px){ .js .beat-s{opacity:.28} .js .beat-s.on{opacity:1} }
.sq{position:relative;padding:clamp(50px,8vw,120px) 0;text-align:center;overflow:hidden}   /* the scattered sequins stay inside this section */
.sq p.k{font-family:var(--label);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--pencil)}
.sq blockquote{font-family:var(--title);font-size:clamp(50px,7.6vw,118px);line-height:.92;letter-spacing:-.035em;max-width:13ch;margin:18px auto 0}
.sq blockquote{position:relative}
.sq .th{position:relative;display:inline-block;width:0;height:0;vertical-align:top}   /* Bri, 28 Nov: the sequins sit behind the T and h */
.sq .th .deco.spill{display:block}
.sq .th .spill img{transition:transform 1.2s cubic-bezier(.22,.61,.36,1)}   /* Bri, 28 Nov: slower, softer gather */   /* phones too: they sit behind the words, never over them */
.sq .sub{max-width:44ch;margin:26px auto 0;color:var(--pencil)}
.sq .btn{margin-top:26px}
@media(max-width:900px){
  .abri .grid,.sgrid{grid-template-columns:1fr}
  .abri .pics{max-width:460px;width:100%;margin:0 auto}
  .splate{position:relative;top:auto;max-width:520px;margin:0 auto}
  .beats-s{gap:56px;padding-top:10px}
  .follow .handle{font-size:clamp(46px,15vw,90px)}
}
'''

handle = ''.join(f'<i style="--n:{i}">{c}</i>' for i, c in enumerate('@brigodard'))
IGSVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6"/></svg>'
LISVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></svg>'

MAIN = f'''
<main>
<section class="abri" id="bri">
  <div class="wrap grid">
    <div class="pics rv">
      <div class="gem fly" aria-hidden="true"><img src="/assets/press/gemini-constellation.webp" alt=""></div>
      <div class="print"><img class="clip" src="/assets/cork/binder-gold.webp" alt=""><img class="ph" src="/assets/bri-portrait.webp" width="880" height="1100" alt="Bri, the astrologer behind Ophi: a black-and-white portrait."></div>
      <div class="note"><img src="/assets/cork/note-lined-clip.webp" alt=""><img class="pin" src="/assets/cork/pin-black.webp" alt=""><span>typical Gemini</span></div>
      SPILLBRI
    </div>
    <div class="rv">
      <p class="label kicker">From the editor ✦ About</p>
      <h1>About Bri.</h1>
      <p class="lede">Ophi is <em>Awakening Astrology</em>. For anyone standing on the edge of a new chapter, get curious, be daring, question what you know.</p>
      {''.join((f'<p class="b drop"><span class="cap">{t[0]}</span>{e(t[1:])}</p>' if i==0 else f'<p class="b">{e(t)}</p>') for i,t in enumerate(BRI))}
      <p class="sign">This is Ophi by Bri.</p>
    </div>
  </div>
</section>

<img class="lace-strip" src="/assets/eph/lace-trim-ink.webp" alt="" aria-hidden="true">

<section class="follow" id="follow">
  <img class="deco fly hide-sm" src="/assets/press/stars-confetti.webp" alt="" style="width:clamp(130px,13vw,200px);right:calc(50% - min(48vw,600px));top:44%">
  <img class="deco spin" src="/assets/journal/chrome-star-2.webp" alt="" style="width:44px;right:18%;top:12%">
  <div class="wrap rv">
    <p class="label kicker" style="justify-content:center">Off the page ✦ Follow along</p>
    <a class="handle" href="{IG}" target="_blank" rel="noopener" aria-label="Follow @brigodard on Instagram"><img class="spark" src="/assets/press/red-sparkles.webp" alt="" aria-hidden="true">{handle}</a>
    <p class="sub">Come say hi on Instagram. DMs are open.</p>
    <div class="row">
      <a class="btn solid" href="{IG}" target="_blank" rel="noopener">{IGSVG}Instagram</a>
      <a class="btn" href="{LI}" target="_blank" rel="noopener">{LISVG}LinkedIn</a>
      <a class="btn" href="#newsletter">The newsletter ↓</a>
    </div>
  </div>
</section>

<section class="serpent" id="ophiuchus">
  <img class="deco spin hide-sm" src="/assets/journal/chrome-star-5.webp" alt="" style="width:50px;left:3%;top:120px">
  <div class="wrap">
    <div class="sec-h rv"><h2 class="h2">The Serpent Bearer</h2><span class="label">Our namesake</span></div>
    <div class="sgrid">
      <figure class="splate rv">
        <div class="print eng"><img class="pl" src="/assets/press/ophiuchus-engraving.webp" width="434" height="606" alt="Ophiuchus, the Serpent Bearer"></div>
        <figcaption class="cap"><span class="label">Ophiuchus</span><span class="label">oh-fee-YOO-kus</span></figcaption>
        <p class="now" id="sunnow"><span class="dot" aria-hidden="true"></span><span>The Sun transits through Ophiuchus Nov 29 to Dec 18</span></p>
      </figure>
      <ol class="beats-s">
        {''.join(f'<li class="beat-s rv"><span class="n">{n}</span><h3>{e(t)}</h3><p>{e(b)}</p>{f'<p class="end{" sign-red" if n=="04" else ""}">{e(c)}</p>' if c else ''}</li>' for n,t,b,c in BEATS)}
      </ol>
    </div>
  </div>
</section>

<section class="sq">
  <div class="wrap rv">
    <p class="k">Ophiuchus asks us to remember:</p>
    <blockquote><span class="th">SPILLQ</span>There is always more to the story.</blockquote>
    <p class="sub">Ophiuchus shows up on your free chart as a coral arc, with a note on where it falls for you. It never replaces your sign. It's one more layer.</p>
    <a class="btn solid" href="/draft-chart/">Find it in your chart →</a>
  </div>
</section>
''' + news + '\n' + close + '\n</main>\n'
MAIN = MAIN.replace('SPILLBRI', spill('sequins-silver-black', 'width:26%;left:2%;bottom:2%', 'hide-sm'))
MAIN = MAIN.replace('SPILLQ', spill('sequins-red-pink', 'width:1.5em;left:-.35em;top:-.3em;transform:rotate(18deg);z-index:-1', '', ' data-gather data-spread="44" data-rest=".05"'))

SCRIPT = r'''
<script>
(function(){
  document.documentElement.classList.add('js');
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
''' + ticker + r'''
  var tune=document.getElementById('tune'), mb=document.getElementById('music');
  mb.addEventListener('click',function(){ if(tune.paused){tune.play();mb.setAttribute('aria-pressed','true');mb.textContent='Music ♪';} else {tune.pause();mb.setAttribute('aria-pressed','false');mb.textContent='Music';} });
  /* collage travels in from an outer ring as each section scrolls into view (same as How It Works) */
  var pcs=[].slice.call(document.querySelectorAll('main .fly'));
  pcs.forEach(function(p){ p.setAttribute('data-base',p.style.transform||''); });
  function measure(){ pcs.forEach(function(p){ p.style.transform=p.getAttribute('data-base'); var o=p.closest('section').getBoundingClientRect(), r=p.getBoundingClientRect();
      var cx=r.left+r.width/2-(o.left+o.width/2), cy=r.top+r.height/2-(o.top+o.height/2), d=Math.hypot(cx,cy)||1;
      p._v=[cx/d*Math.max(220,innerWidth*.18), cy/d*Math.max(150,innerHeight*.18), cx>0?24:-24]; p._y=r.top+r.height/2+scrollY; }); fly(); }
  function fly(){ var vh=innerHeight; pcs.forEach(function(p){ if(!p._v) return; var t=(vh*1.08-(p._y-scrollY))/(vh*.62); t=Math.max(0,Math.min(1,t));
      var m=(reduce||innerWidth<=900||matchMedia("(pointer:coarse)").matches)?0:Math.pow(1-t,2.2), v=p._v; p.style.transform='translate('+(v[0]*m)+'px,'+(v[1]*m)+'px) rotate('+(v[2]*m)+'deg) '+p.getAttribute('data-base'); p.style.opacity=Math.max(0,1-1.6*m); }); }
  addEventListener('scroll',fly,{passive:true}); addEventListener('resize',measure); addEventListener('load',measure); measure();
  /* the Serpent Bearer: the beat in the middle of the screen is read, the others rest */
  var bs=[].slice.call(document.querySelectorAll('.beat-s'));
  function mark(){ var mid=innerHeight*.5,best=null,bd=1e9; bs.forEach(function(b){var r=b.getBoundingClientRect(),d=Math.abs(r.top+r.height/2-mid); if(d<bd){bd=d;best=b;}}); bs.forEach(function(b){b.classList.toggle('on',b===best);}); }
  addEventListener('scroll',mark,{passive:true}); addEventListener('resize',mark); mark();
  /* Bri, 28 Nov 2026: the Sun's transit through Ophiuchus, tracked to the minute (IAU constellation boundaries,
     worked out with astropy for 2026-2040; Los Angeles dates). Entry and exit times in UTC. */
  var OPH=[["2026-11-30T05:37+00:00", "2026-12-18T13:03+00:00"], ["2027-11-30T11:44+00:00", "2027-12-18T19:18+00:00"], ["2028-11-29T17:47+00:00", "2028-12-18T01:17+00:00"], ["2029-11-30T00:03+00:00", "2029-12-18T07:29+00:00"], ["2030-11-30T06:12+00:00", "2030-12-18T13:46+00:00"], ["2031-11-30T12:25+00:00", "2031-12-18T19:50+00:00"], ["2032-11-29T18:39+00:00", "2032-12-18T02:07+00:00"], ["2033-11-30T00:40+00:00", "2033-12-18T08:17+00:00"], ["2034-11-30T06:53+00:00", "2034-12-18T14:20+00:00"], ["2035-11-30T13:02+00:00", "2035-12-18T20:35+00:00"], ["2036-11-29T19:05+00:00", "2036-12-18T02:37+00:00"], ["2037-11-30T01:20+00:00", "2037-12-18T08:47+00:00"], ["2038-11-30T07:26+00:00", "2038-12-18T15:03+00:00"], ["2039-11-30T13:33+00:00", "2039-12-18T21:02+00:00"], ["2040-11-29T19:45+00:00", "2040-12-18T03:13+00:00"]];
  try{
    var s=document.getElementById('sunnow'),t=s.querySelector('span:last-child'),now=new Date();
    var fmt=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Los_Angeles',year:'numeric',month:'2-digit',day:'2-digit'});
    var day=function(d){return Date.parse(fmt.format(d)+'T00:00:00Z')/864e5;};   /* Los Angeles calendar day number */
    var md=function(d,y){return new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',month:'short',day:'numeric',year:y?'numeric':undefined}).format(d);};
    var today=day(now),msg='',live=true;
    for(var i=0;i<OPH.length;i++){
      var a=new Date(OPH[i][0]),b=new Date(OPH[i][1]),da=day(a),db=day(b);
      if(today<da-1||(today>db)||(today===db&&now>=b)){ if(now<a){ var yr=a.getFullYear()!==now.getFullYear(); msg='The Sun transits through Ophiuchus '+md(a,false)+' to '+md(b,yr); live=false; break;} continue; }
      if(today===da-1) msg='The Sun arrives in Ophiuchus tomorrow';
      else if(today===da) msg=now<a?'The Sun arrives in Ophiuchus today':'The Sun arrived in Ophiuchus today';
      else if(today===db-1) msg='The Sun leaves Ophiuchus tomorrow';
      else if(today===db) msg='The Sun leaves Ophiuchus today';
      else msg='The Sun is currently transiting through Ophiuchus';
      break;
    }
    if(msg){ t.textContent=msg; s.classList.toggle('live',live); }
  }catch(err){}
''' + seqjs.replace("var k=sp.hasAttribute('data-gather')?1-t:","var rest=parseFloat(sp.getAttribute('data-rest')||0), k=sp.hasAttribute('data-gather')?rest+(1-rest)*(1-t):").replace("t=Math.max(0,Math.min(1,(1.05-c)/0.55));","t=Math.max(0,Math.min(1,(1.25-c)/0.95)); t=t*t*(3-2*t);").replace("b[1]*k*4","b[1]*k*(+sp.getAttribute('data-spread')||4)").replace("b[2]*k*4","b[2]*k*(+sp.getAttribute('data-spread')||4)") + cursor + reveal + '\n})();\n</script>'

page = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex, nofollow">\n'
        '<title>About Bri and Ophiuchus | Ophi by Bri</title>\n'
        '<meta name="description" content="Meet Bri, the astrologer behind Ophi by Bri, and the story of Ophiuchus, the Serpent Bearer and thirteenth constellation Ophi is named after.">\n'
        '<link rel="canonical" href="https://ophibybri.com/about/">\n'
        '<meta property="og:title" content="About Bri and Ophiuchus | Ophi by Bri">\n'
        '<meta property="og:description" content="Meet Bri, and the story of Ophiuchus, the Serpent Bearer Ophi is named after.">\n'
        '<meta property="og:url" content="https://ophibybri.com/about/">\n<meta property="og:type" content="website">\n'
        '<link rel="icon" href="/assets/favicon.png">\n<!-- Bri, 28 Nov 2026: About page in the new style. -->\n'
        '<style>' + style + CSS + '</style>\n</head>\n<body>\n\n' + header + '\n' + MAIN + '\n' + footer +
        '\n<div class="draftnote label">Draft About, not live</div>\n' + SCRIPT + '\n</body>\n</html>\n')
page = page.replace('href="/about/">About</a>', 'href="/draft-about/" aria-current="page">About</a>')
os.makedirs(ROOT + 'draft-about', exist_ok=True)
open(ROOT + 'draft-about/index.html', 'w').write(page); print(len(page))
