import re, sys, html as H_
sys.path.insert(0,'/home/claude/ophi-site/tools'); sys.path.insert(0,'/home/claude/work'); import book_content as BC
H=open('/home/claude/ophi-site/draft-home/index.html').read()
S=open('/home/claude/ophi-site/draft-season/index.html').read()
style=re.search(r'<style>(.*?)</style>',H,re.S).group(1)
beatcss=re.search(r'(\.beats\{list-style:none.*?\.beat \.q\{[^}]*\})',S,re.S).group(1)
header=re.search(r'(<header class="mast">.*?<audio id="tune"[^>]*></audio>)',H,re.S).group(1)
news=re.search(r'(<section class="news" id="newsletter">.*?</section>)',H,re.S).group(1)
footer=re.search(r'(<footer>.*?</footer>\n<div class="glow"[^>]*></div>)',H,re.S).group(1)
cursor=re.search(r'(  /\* silver stars turn only while.*?)  /\* reveal \*/',H,re.S).group(1)
cursor=re.sub(r"  /\* Book a Reading banner \*/.*?\n  document.getElementById\('panrun'\)[^\n]*\n","",cursor,flags=re.S)
reveal=re.search(r'(  /\* reveal \*/.*?)\n\}\)\(\);',H,re.S).group(1)
ticker=re.search(r'(  /\* ticker \*/.*?)  /\* this season:',H,re.S).group(1)
e=H_.escape
def para(t): return ''.join('<p>%s</p>'%re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',e(x.strip())) for x in t.split('\n\n'))
TOPIC='Growth &amp; Redirection'

R=[ # Bri, 27 Nov 2026: new structure. Meet Yourself is the easy start; Growth & Redirection is an intake that maps 3-4 follow-ups.
 dict(id='meet-yourself',name='Meet Yourself',kick='Start here',price='69',total='$72.45',time='30-minute reading',
   tag="Your foundational chart reading.",
   body="A quick, friendly introduction to your chart. We'll look at your Sun, Moon, Rising and Ascendant ruler and what that energy means for you. No deep dives and no jargon, just enough to meet yourself and see if you'd like to go further.",
   pts=['Your Sun, Moon and Rising','Your Ascendant ruler','A first look at the energy you carry'],
   cal='https://cal.com/ophibybri/meet-yourself',gift='#gift',
   art='/assets/press/chart-wheel.webp',seq='sequins-red-pink',breathe=False,art_w='80%',strip='tape-grey',hand=True,arrow=True,
   bits=[('newsprint-torn-wide','left:-3%;top:4%;width:min(44%,560px)','-300,-60,-8'),('newsprint-crumpled','right:-2%;bottom:-2%;width:min(26%,320px)','260,140,12')]),
 dict(id='growth-redirection',name='Growth &amp; Redirection',sub='Intake session',kick='Ready to work through something',price='109',total='$114.45',time='55-minute session',
   tag="Saturn return. Breakup. Job loss. Career change. Feeling unsure...",
   body="This reading is to help you navigate growth and big changes through a detailed analysis of your chart and the planets in transit.\n\nBring 1–2 specific situations or questions, and we'll explore your birth chart to build a practical and personalized plan. This is a more direct approach into what's happening in your world right now.\n\nThis is best used as an intake session, with bi-weekly or monthly follow ups.",
   pts=["Bring the challenges coming up for you","Your birth chart and the transits ahead","A plan of 3–4 follow-up sessions"],
   cal='https://cal.com/ophibybri/growth-redirection',gift='#gift',
   art='/assets/press/saturn-doodle.webp',seq='sequins-glass',breathe=False,art_w='86%',strip='tape-long',label='label-buzzing',
   bits=[('newsprint-diagonal','right:-3%;top:2%;width:min(32%,400px)','300,-120,14'),('tape-cream','right:max(10%,calc(50% - 470px));top:6%;width:min(13%,150px);transform:rotate(78deg)','220,-200,40')]),
 dict(id='follow-up',name='Follow-Up Session',kick='After your intake',price='89',total='$93.45',time='45-minute session',
   tag="Building, session by session.",
   body="After your intake session. Covering major chart patterns and current/future transits, picked from the plan we built during your intake. Whether you're looking to address love, work, family, we go deep in specific sections, and talk through what to actually do with what's in front of you. You leave each session with your recording and takeaways, and the next session builds on the last. Built to achieve a goal.",
   pts=['Built on your intake and your goals','One topic and its transits each session','Book them at your own pace'],
   cal='https://cal.com/ophibybri/follow-up',gift=None,
   art='/assets/press/relic-hourglass.svg',seq='sequins-silver-black',breathe=False,art_w='62%',strip=None,note="you\u2019re doing<br>great, sweetie",
   bits=[('newsprint-ribbon','left:-4%;top:6%;width:min(46%,560px);transform:rotate(-8deg)','-320,-80,-10'),('newsprint-star','left:max(18%,calc(50% - 400px));top:5%;width:min(9%,110px)','-60,-220,40')]),
 dict(id='personal-glance',name='A Personal Glance',kick='Not ready for a call?',price='24',total='$25.20',time='3-page digital PDF',
   btn='Get your takeaway',
   tag="Just the takeaway.",
   body="If you're not ready for a reading, or you're just looking for a simple introduction to your chart, this is a great place to start getting curious. It doesn't cover one specific topic, but it gives you a general sense of your own energy and how you approach the world.\n\nEnter your birth date, time and place at checkout. Bri prepares it by hand, and it arrives in your inbox within 3 days. It's a lovely way in, and a gentle introduction before a Meet Yourself reading.",
   pts=['Your birth chart',('Sun, Moon and Rising','Rising only if you know your birth time'),'Your biggest strengths and points of tension','Personal reflections'],
   cal='https://buy.stripe.com/9B66oI7T34b29T3cla4c805',gift=None,
   art='/assets/shop/sample-chart.png',seq='sequins-coral-lilac',breathe=False,art_w='88%',strip=None,
   bits=[('newsprint-strip-long','left:-3%;bottom:2%;width:min(34%,420px);transform:rotate(-4deg)','-300,-60,-8'),('newsprint-star','right:max(14%,calc(50% - 420px));top:4%;width:min(8%,100px)','60,-220,40')]),
]
from spill import spill
def offer(r,i):
    flip=' flip' if i%2 else ''
    seq=spill(r['seq'],'width:46%;'+('left:-6%' if i%2 else 'right:-6%')+';bottom:-4%','',' data-breathe' if r['breathe'] else '')
    sub=f"<span class=\"sub\">{r['sub']}</span>" if r.get('sub') else ''
    gift=f"<a class=\"gift\" href=\"{r['gift']}\">or gift it</a>" if r['gift'] else ''
    bits=''.join(f'<img class="fly b{j}" data-from="{f}" src="/assets/press/{n}.webp" alt="" aria-hidden="true" style="{st}">' for j,(n,st,f) in enumerate(r['bits']))
    kick=f"<p class=\"hand-k\">{r['kick']}</p>" if r.get('hand') else f"<p class=\"label kicker\">{r['kick']}</p>"
    strip=r.get('strip')
    title=(f"<h2 class=\"h2 strip s-{strip}\"><img class=\"fly sbg\" data-path=\"{'40,-170,45' if strip=='tape-grey' else '-120,-160,-28'}\" src=\"/assets/press/{strip}.webp\" alt=\"\" aria-hidden=\"true\"><span>{r['name']}</span>" + ("<img class=\"fly arrowh\" data-from=\"0,0,60\" src=\"/assets/press/arrow-hook.webp\" alt=\"\" aria-hidden=\"true\">" if r.get('arrow') else '') + "</h2>") if strip else f"<h2 class=\"h2\">{r['name']}</h2>"
    label=f"<img class=\"blabel\" src=\"/assets/press/{r['label']}.webp\" alt=\"\" aria-hidden=\"true\">" if r.get('label') else ''
    note=f"<div class=\"lnote fly\" data-from=\"240,160,18\"><img src=\"/assets/press/lined-paper.webp\" alt=\"\"><span>{r['note']}</span></div>" if r.get('note') else ''
    return f'''
<article class="offer{flip}" id="{r['id']}">
  {bits}{note}
  <div class="pic rv">{seq}<a href="{r['cal']}" target="_blank" rel="noopener" aria-label="Book {r['name']}"><img class="art" src="{r['art']}" alt="" aria-hidden="true" style="width:{r['art_w']};height:{r['art_w']}">{label}</a></div>
  <div class="txt rv">
    {kick}
    {title}{sub}
    <div class="meta"><span class="price">${r['price']}<small>+ GST</small></span><span class="label">{r['time']}</span></div>
    <p class="tagl">{e(r['tag'])}</p>
    <ul class="pts">{''.join(('<li>'+e(x[0])+'<span class="ptnote">'+e(x[1])+'</span></li>') if isinstance(x,tuple) else ('<li>'+e(x)+'</li>') for x in r['pts'])}</ul>
    <details class="more"><summary class="label">Read more</summary>{para(r['body'])}</details>
    <div class="acts"><a class="btn solid" href="{r['cal']}" target="_blank" rel="noopener">{r.get('btn','Book '+r['name'])} →</a>{gift}</div>
  </div>
</article>'''

FAQ=[list(q) for q in BC.FAQ]
NEWA={'faq-which':"Start with Meet Yourself if you've never had your chart read. It's a quick, friendly look at your Sun, Moon, Rising and Ascendant ruler.\n\nBook a Growth & Redirection intake when you're navigating something big, like a Saturn return, a breakup, a job loss, a career change or just feeling unsure, and want to work through it over a few sessions. Follow-up sessions build on that intake.",
 'faq-session':"Every session is one-on-one and virtual. Pick a time on the booking page and you'll receive a link to join by email. Meet Yourself is 30 minutes. A Growth & Redirection intake is 55 minutes, and follow-ups are 45. Come as you are, with any questions you'd like to bring.",
 'faq-send':"Your date of birth, your time of birth (as exact as you can find it) and the city and country you were born in. You'll enter them when you book. Booking an intake? Add a few words about what's coming up for you in the booking notes.",
 'faq-takeaways':"Every session comes with the full recording and personalized takeaways.\n\nAfter a Growth & Redirection intake you also get your session plan: the topics and transits we'll cover in your follow-ups. Everything arrives in a private folder that only your email can open."}
for q in FAQ:
    if q[0] in NEWA: q[2]=NEWA[q[0]]
faq=''.join('<li class="beat rv"><button type="button" aria-expanded="false"><span class="n">%02d</span><span class="h">%s</span><span class="pm" aria-hidden="true">+</span></button><div class="more"><div>%s</div></div></li>'%(n+1,e(q[1]),para(q[2].replace('{topic}','Growth & Redirection'))) for n,q in enumerate(FAQ))
pol=[x.strip() for x in BC.POLICY.split('\n\n')]

CSS=r'''
.pts .ptnote{display:block;font-size:.78em;opacity:.65;margin-top:2px;letter-spacing:.02em}
/* ================= BOOK A READING (draft) ================= */
.bfront{position:relative;padding:clamp(50px,7vw,100px) 0 clamp(30px,4vw,60px);text-align:center}
.bfront h1{font-family:var(--title);font-weight:400;font-size:clamp(76px,12vw,180px);line-height:.85;letter-spacing:-.04em}
.bfront .lead{font-family:var(--title);font-size:clamp(24px,2.6vw,36px);line-height:1.1;letter-spacing:-.01em;max-width:26ch;margin:26px auto 0}
.bfront .sub{max-width:56ch;margin:16px auto 0;color:var(--pencil)}
.chips{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:28px}
.chips a{font-family:var(--label);font-size:11px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;border:1.5px solid var(--ink);padding:10px 14px;transition:background .2s,color .2s}
.chips a:hover{background:var(--ink);color:var(--paper)}
.offer{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(30px,6vw,90px);align-items:center;max-width:var(--max);margin:0 auto;padding:clamp(50px,7vw,100px) var(--pad)}
.offer.flip .pic{order:2}
.offer + .offer{border-top:1px solid rgba(22,19,16,.25)}
.offer .pic{position:relative;aspect-ratio:1;display:grid;place-items:center}
.offer .pic a{position:relative;display:grid;place-items:center;width:100%;height:100%;transition:transform .6s var(--ease)}
.offer .pic a:hover{transform:scale(1.05) rotate(-3deg)}
.offer.flip .pic a:hover{transform:scale(1.05) rotate(3deg)}
.offer .art{width:78%;height:78%;object-fit:contain;position:relative;z-index:1}
.offer .seq{position:absolute;width:44%;right:-4%;bottom:-2%;z-index:0}
.offer.flip .seq{right:auto;left:-4%;transform:scaleX(-1)}
.offer{overflow:visible}
.offer > .fly{position:absolute;z-index:0;pointer-events:none;height:auto;will-change:transform}
.offer .pic,.offer .txt{position:relative;z-index:1}
.offer .txt{z-index:2}
.hand-k{font-family:var(--hand);color:var(--red);font-size:clamp(24px,2.4vw,32px);line-height:1;margin-bottom:-4px}
.strip{position:relative;display:inline-block;padding:.12em .32em .02em;margin-left:-.18em}
.strip::before{display:none}
.strip .sbg{position:absolute;z-index:-1;pointer-events:none;width:auto;max-width:none}
.s-tape-grey .sbg{left:-6%;top:-14%;width:114%;height:124%}
.s-tape-long .sbg{left:-10%;top:-8%;width:124%;height:114%;opacity:.9}
.strip .arrowh{position:absolute;right:-.85em;top:-.25em;width:.7em}
.blabel{position:absolute;left:50%;bottom:22%;width:38%;transform:translateX(-40%) rotate(-4deg);z-index:2}
.lnote{position:absolute;right:-1%;bottom:-3%;width:min(22%,280px);z-index:0;pointer-events:none}
.lnote img{width:100%;display:block}
.lnote span{position:absolute;left:50%;top:50%;width:92%;font-family:var(--hand);color:var(--red);font-size:clamp(15px,1.5vw,21px);line-height:1.45;text-align:center;white-space:nowrap;transform:translate(-50%,-50%) rotate(62deg)}
.strip::before{content:"";position:absolute;inset:-6% -5%;background:url(/assets/press/torn-paper-strip.webp) center/100% auto no-repeat;z-index:-1;filter:drop-shadow(0 6px 10px rgba(22,19,16,.12))}
.strip span{position:relative}
.offer .sub{display:block;font-family:var(--label);font-size:12px;letter-spacing:.18em;text-transform:uppercase;margin-top:12px;color:var(--pencil)}
.offer .txt{position:relative;z-index:1}
.pair{position:relative;padding:clamp(60px,8vw,110px) 0;text-align:center}
.pair h2{font-size:clamp(56px,8vw,120px);margin-top:14px}
.pair .body{font-family:var(--title);font-size:clamp(20px,2vw,28px);line-height:1.25;max-width:36ch;margin:24px auto 0;text-wrap:balance}
.pair .fine{margin-top:20px;color:var(--gray);font-size:10px}
.path{position:relative;padding:clamp(40px,6vw,90px) 0}
.path ol{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,3vw,46px);margin-top:clamp(30px,4vw,50px);counter-reset:s}
.path li{counter-increment:s;border-top:1px solid var(--ink);padding-top:16px;position:relative}
.path li::before{content:counter(s,decimal-leading-zero);font-family:var(--title);font-size:clamp(54px,6vw,84px);line-height:1;display:block}
.path li:not(:last-child)::after{content:"→";position:absolute;right:-.9em;top:30px;font-size:26px}
.path li b{display:inline-block;font-family:var(--label);font-weight:400;font-size:11px;letter-spacing:.14em;text-transform:uppercase;background:var(--red);padding:6px 9px;margin:12px 0 10px}
.path h3{font-family:var(--title);font-weight:400;font-size:clamp(26px,2.6vw,36px);line-height:1}
.path li p{color:var(--pencil);font-size:14px;max-width:30ch;margin:8px 0}
.path .tz{margin-top:30px;text-align:center;color:var(--gray);max-width:70ch;margin-left:auto;margin-right:auto}
.gifts{position:relative;padding:clamp(40px,6vw,90px) 0}
.gifts h2{font-size:clamp(48px,6vw,86px)}
.gifts .intro{max-width:56ch;margin:6px auto 0;text-align:center;color:var(--pencil)}
.gcards{display:grid;grid-template-columns:repeat(2,minmax(0,420px));justify-content:center;gap:clamp(24px,4vw,60px);margin-top:clamp(30px,4vw,50px)}
.gc{margin:0;display:flex;flex-direction:column;align-items:center;text-align:center}
.card-g{position:relative;width:100%;aspect-ratio:1.62;background:var(--ink);color:var(--cream);border-radius:12px;padding:7% 7% 5%;display:flex;flex-direction:column;box-shadow:0 22px 34px -18px rgba(22,19,16,.55);transform:rotate(var(--r,-2deg));transition:transform .4s var(--ease)}
.gc:nth-child(2) .card-g{--r:2deg}
.gc:hover .card-g{transform:rotate(0) scale(1.03)}
.gtop{display:flex;justify-content:space-between;align-items:baseline;padding-right:10%;border-bottom:1px solid rgba(236,231,220,.35);padding-bottom:8px;font-family:var(--label);font-size:clamp(8px,.8vw,11px);letter-spacing:.3em;text-transform:uppercase}
.glogo{font-family:var(--title);font-size:clamp(16px,1.6vw,22px);letter-spacing:0;text-transform:none}.glogo i{font-size:.55em}
.g1{font-family:var(--label);font-size:clamp(8px,.75vw,10px);letter-spacing:.3em;text-transform:uppercase;margin-top:auto}
.gname{font-family:var(--title);font-size:clamp(26px,3vw,40px);line-height:1;margin-top:6px}
.ghand{font-family:var(--hand);font-size:clamp(12px,1.15vw,16px);margin-top:8px;white-space:nowrap}
.gbot{margin-top:auto;border-top:1px solid rgba(236,231,220,.35);padding-top:8px;font-family:var(--label);font-size:clamp(7px,.7vw,9.5px);letter-spacing:.14em;text-transform:uppercase;white-space:nowrap}
.card-g .gb{position:absolute;width:20%;right:-9%;top:-20%}
.card-g .gs{position:absolute;width:13%;left:-5%;bottom:-8%}
.gthought{font-family:var(--hand);font-size:22px;margin-top:22px}
.gc figcaption{display:flex;flex-direction:column;align-items:center;gap:12px;margin-top:10px}
.gp{font-family:var(--label);font-size:12px;letter-spacing:.14em;text-transform:uppercase}.gp small{font-size:10px;opacity:.75}
.gfine{max-width:620px;margin:28px auto 0;text-align:center;font-size:13px;color:var(--pencil)}
.offer h2{font-size:clamp(46px,5.6vw,80px);margin-top:14px}
.offer .meta{display:flex;align-items:baseline;gap:18px;flex-wrap:wrap;margin-top:18px}
.offer .price{font-family:var(--title);font-size:clamp(40px,4vw,56px);line-height:1}
.offer .price small{font-family:var(--label);font-size:11px;letter-spacing:.14em;margin-left:6px}
.offer .meta .label{color:var(--pencil)}
.offer .tagl{font-family:var(--title);font-size:clamp(22px,2.2vw,30px);line-height:1.1;margin-top:18px;max-width:22ch}
.pts{list-style:none;margin-top:18px;border-top:1px solid var(--ink)}
.pts li{padding:10px 0 9px 26px;border-bottom:1px solid rgba(22,19,16,.25);position:relative;font-size:14px}
.pts li::before{content:"✦";position:absolute;left:2px;color:var(--red)}
.offer details.more{margin-top:14px}
.offer details.more summary{cursor:pointer;list-style:none;color:var(--pencil);text-decoration:underline;text-underline-offset:5px}
.offer details.more summary::-webkit-details-marker{display:none}
.offer details.more p{margin-top:10px;color:var(--pencil);max-width:56ch}
.offer .acts{display:flex;align-items:center;gap:20px;flex-wrap:wrap;margin-top:26px}
.offer .gift{font-family:var(--label);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink);text-underline-offset:5px}
.offer .gift:hover{color:var(--red)}
.steps{position:relative;padding:clamp(60px,8vw,110px) 0}
.steps ol{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,3vw,46px);margin-top:clamp(30px,4vw,50px);counter-reset:s}
.steps li{counter-increment:s;border-top:1px solid var(--ink);padding-top:16px}
.steps li::before{content:counter(s,decimal-leading-zero);font-family:var(--title);font-size:clamp(54px,6vw,84px);line-height:1;display:block}
.steps li b{display:inline-block;font-family:var(--label);font-weight:400;font-size:11px;letter-spacing:.14em;text-transform:uppercase;background:var(--red);padding:6px 9px;margin:12px 0 10px}
.steps li p{color:var(--pencil);font-size:14px;max-width:30ch}
.steps .tz{margin-top:30px;text-align:center;color:var(--gray)}
.giftsec{position:relative;padding:clamp(20px,4vw,50px) 0 clamp(60px,8vw,100px)}
.giftsec .sheet{position:relative;max-width:1000px;margin:0 auto;padding:clamp(44px,5vw,70px) clamp(24px,5vw,70px);text-align:center}
.giftsec .sheet::before{content:"";position:absolute;inset:0;background:url(/assets/press/torn-paper-strip.webp) center/100% auto no-repeat;filter:drop-shadow(0 16px 22px rgba(22,19,16,.16));z-index:0}
.giftsec .sheet > *{position:relative;z-index:1}
.giftsec h2{font-size:clamp(44px,5.4vw,76px)}
.giftsec .sub{max-width:52ch;margin:14px auto 0;color:var(--pencil)}
.giftsec .row{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:24px}
.giftsec .fine{margin-top:16px;font-size:11.5px;color:var(--gray)}
.faq{position:relative;padding:clamp(50px,7vw,100px) 0}
.faq .grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.7fr);gap:clamp(30px,5vw,80px);align-items:start;margin-top:clamp(26px,3vw,40px)}
.faq .aside{position:sticky;top:30px}
.faq .aside h3{font-family:var(--title);font-weight:400;font-size:clamp(28px,2.8vw,40px);line-height:1.05}
.pol{list-style:none;margin-top:18px}
.pol li{padding:12px 0;border-top:1px solid rgba(22,19,16,.3);font-size:13.5px;color:var(--pencil)}
.pol li b{display:block;font-family:var(--label);font-weight:400;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink);margin-bottom:4px}
.beat .more p a{color:var(--ink)}
.sec-h{display:flex;align-items:baseline;justify-content:space-between;gap:20px;border-bottom:1px solid var(--ink);padding-bottom:12px}
.sec-h h2{font-size:clamp(42px,5.6vw,76px)}
.sec-h .label{color:var(--pencil)}
@media(max-width:900px){
  .offer{grid-template-columns:1fr}
  .offer{padding-top:30px;padding-bottom:60px}
  .offer > .fly.b0{left:-6%!important;top:0!important;width:62%!important}
  .offer > .fly.b1{left:auto!important;right:-6%!important;top:auto!important;bottom:-2%!important;width:42%!important}
  #growth-redirection > .fly.b0{left:auto!important;right:-6%!important;top:0!important;bottom:auto!important;width:46%!important}
  #growth-redirection > .fly.b1{left:auto!important;right:12%!important;top:2%!important;bottom:auto!important;width:20%!important}
  #follow-up > .fly.b0{left:-8%!important;top:2%!important;width:66%!important}
  #follow-up > .fly.b1{left:58%!important;top:0!important;width:16%!important}
  .lnote{width:38%;right:-4%;bottom:-2%}.offer.flip .pic{order:0}.offer .pic{max-width:420px;margin:0 auto;width:100%}
  .path ol{grid-template-columns:1fr}.path li::after{display:none}
  .gcards{grid-template-columns:minmax(0,420px)}
  .faq .grid{grid-template-columns:1fr}.faq .aside{position:static}
}
'''+beatcss

MAIN=f'''
<main>
<section class="bfront">
  <img class="deco spin" src="/assets/journal/chrome-star-1.webp" alt="" style="width:58px;left:10%;top:30%">
  <img class="deco hide-sm" src="/assets/press/doodle-stars.webp" alt="" style="width:clamp(100px,10vw,140px);right:calc(50% - min(44vw,560px));top:clamp(60px,7vw,100px);opacity:.85">
  <div class="wrap">
    <p class="label kicker" style="justify-content:center">Meet Yourself ✦ Growth &amp; Redirection ✦ Follow-Ups</p>
    <h1 style="margin-top:18px">Book a Reading.</h1>
    <p class="lead">Astrology is a highly precise and personalized tool that works with who you are to find your best answers.</p>
    <p class="sub">Every reading is designed to offer you a little perspective. If you're not sure where to start, Meet Yourself is a great place to get a general overview of everything that's going on in your personal sky.</p>
    <div class="chips">{''.join('<a href="#%s">%s</a>'%(r['id'],r['name']) for r in R)}<a href="#gift">Gift a reading</a></div>
  </div>
</section>
{''.join(offer(r,i) for i,r in enumerate(R))}
<section class="pair">
  <div class="wrap rv">
    <p class="label kicker" style="justify-content:center">Astrology + counselling</p>
    <h2 class="h2">Expect a <em>breakthrough.</em></h2>
    <p class="body">Astrology isn't therapy, and it isn't trying to be. But alongside counselling, it can be a powerful pairing. Your chart gives you language for patterns you've felt for years, and the transits show why certain things are surfacing now. For a lot of people, seeing their story mapped out in the sky is what makes the work they're already doing finally click.</p>
    <p class="fine label">Reflective, spiritual guidance. Not a substitute for therapy or medical advice.</p>
  </div>
</section>

<section class="path">
  <img class="deco spin" src="/assets/journal/chrome-star-4.webp" alt="" style="width:46px;right:6%;top:40px">
  <div class="wrap">
    <div class="sec-h rv"><h2 class="h2">How It Works</h2><span class="label">Your path</span></div>
    <ol>
      <li class="rv"><b>Curious?</b><h3>Meet Yourself</h3><p>A 30-minute first look at your chart. A great place to start and build upon.</p><span class="label">$69</span></li>
      <li class="rv"><b>Ready to work on something?</b><h3>Intake session</h3><p>Reviewing patterns, blockages and growth opportunities around your specific concerns. Highly personalized.</p><span class="label">$109</span></li>
      <li class="rv"><b>Breakthrough</b><h3>3–4 follow-ups</h3><p>Based on your intake, we address your concerns through your natal chart and the current planets and transits. Best completed over several follow-ups, at your discretion.</p><span class="label">$89 each</span></li>
    </ol>
    <p class="tz label">Pick your time, share your birth details and pay securely through Stripe, all in one step. Bri is on Pacific Time; booking times show in your own time zone.</p>
  </div>
</section>

<section class="gifts" id="gift">
  <img class="deco spin" src="/assets/journal/chrome-star-1.webp" alt="" style="width:48px;left:6%;top:30%">
  <div class="wrap">
    <div class="sec-h rv" style="justify-content:center;border:0"><h2 class="h2">Gift a <em>Reading.</em></h2></div>
    <p class="intro rv">Know someone who would enjoy a reading? Gift them their star power. They get a gift card by email within minutes, with a private link to book a time that suits them. You don't need their birth details. They add this themselves.</p>
    <div class="gcards">
      <figure class="gc rv"><div class="card-g"><img class="gb" src="/assets/eph/lace-butterfly-ink.webp" alt="" aria-hidden="true"><div class="gtop"><span class="glogo"><span class="wave-o">O</span>phi <i>by Bri</i></span><span>Gift card</span></div>
        <p class="g1">One reading ✦ just for you</p><p class="gname">Meet <em>Yourself</em></p><p class="ghand">a 30-minute reading with time for questions</p><div class="gbot">Awakening Astrology ✦ Readings by Bri Godard</div></div>
        <p class="gthought">someone thought of you</p><figcaption><span class="gp">$72.45 <small>incl. GST</small></span><a class="btn solid" href="https://buy.stripe.com/4gMbJ2flv22U8OZ1Gw4c803" target="_blank" rel="noopener">Gift this reading</a></figcaption></figure>
      <figure class="gc rv"><div class="card-g"><img class="gs" src="/assets/journal/chrome-star-0.webp" alt="" aria-hidden="true"><div class="gtop"><span class="glogo"><span class="wave-o">O</span>phi <i>by Bri</i></span><span>Gift card</span></div>
        <p class="g1">One session ✦ just for you</p><p class="gname">Growth &amp; <em>Redirection</em></p><p class="ghand">an intake session to start the work</p><div class="gbot">Awakening Astrology ✦ Readings by Bri Godard</div></div>
        <p class="gthought">someone thought of you</p><figcaption><span class="gp">$114.45 <small>incl. GST</small></span><a class="btn solid" href="https://buy.stripe.com/4gM00k1uF0YQd5f4SI4c804" target="_blank" rel="noopener">Gift this reading</a></figcaption></figure>
    </div>
    <p class="gfine">Each gift is for one reading and is valid for one year from purchase. The cancellation policy below applies once it's booked.</p>
  </div>
</section>

<section class="faq" id="faq">
  <div class="wrap">
    <div class="sec-h rv"><h2 class="h2">Questions</h2><span class="label">Click on a question</span></div>
    <div class="grid">
      <div class="aside rv"><h3>POLICYTITLE</h3><ul class="pol">POLICYITEMS</ul></div>
      <ol class="beats" id="beats">FAQITEMS</ol>
    </div>
  </div>
</section>
NEWS
</main>
'''

SCRIPT=r'''
<script src="/assets/motion.js"></script>
<script>
(function(){
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
'''+ticker+r'''
  var tune=document.getElementById('tune'), mb=document.getElementById('music');
  mb.addEventListener('click',function(){ if(tune.paused){tune.play();mb.setAttribute('aria-pressed','true');mb.textContent='Music ♪';} else {tune.pause();mb.setAttribute('aria-pressed','false');mb.textContent='Music';} });
  document.querySelectorAll('.beat button').forEach(function(b){ b.addEventListener('click',function(){ var li=b.parentNode, on=li.hasAttribute('open-b'); if(on) li.removeAttribute('open-b'); else li.setAttribute('open-b',''); b.setAttribute('aria-expanded',!on); }); });
  /* Bri, 27 Nov: collage pieces start on an outer ring around each reading and travel in to their places,
     each on its own timing as it scrolls into view. Tape behind titles uses its own path (data-path). */
  if(window.ophiFly) ophiFly('.offer .fly',{scope:'.offer',x0:230,xk:.19,y0:160,yk:.19});   /* Bri, 29 Nov 2026: shared motion, smooth on phones too */
  var h=location.hash.slice(1), t=h&&document.getElementById(h); if(t&&t.classList.contains('beat')) t.setAttribute('open-b','');
'''+cursor+reveal+'\n})();\n</script>'
MAIN=MAIN.replace('POLICYTITLE',e(BC.POLICY_TITLE)).replace('POLICYITEMS','<li><b>Rescheduling</b>%s</li><li><b>More than 24 hours before</b>%s</li><li><b>Less than 24 hours before</b>%s</li>'%(e(pol[0]),e(pol[1].split('? ',1)[-1]),e(pol[2].split('? ',1)[-1]))).replace('FAQITEMS',faq).replace('NEWS',news)
faqids=[q[0] for q in FAQ]
for n,i in enumerate(faqids): MAIN=MAIN.replace('<li class="beat rv"><button','<li class="beat rv" id="%s"><button'%i,1)
page=('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex, nofollow">\n'
 '<title>Book a Reading | Ophi by Bri</title>\n<link rel="icon" href="/assets/favicon.png">\n<!-- Bri, 27 Nov 2026: draft Book a Reading page in the new style. Not linked anywhere. -->\n'
 '<style>'+style+CSS+'</style>\n</head>\n<body>\n\n'+header+'\n'+MAIN+'\n'+footer+'\n<div class="draftnote label">Draft Book a Reading, not live</div>\n'+SCRIPT+'\n</body>\n</html>\n')
page=page.replace('href="/book/">Readings</a>','href="/draft-book/" aria-current="page">Readings</a>')
open('/home/claude/ophi-site/draft-book/index.html','w').write(page); print(len(page))
