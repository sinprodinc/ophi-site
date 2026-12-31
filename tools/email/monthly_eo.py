#!/usr/bin/env python3
"""The monthly rising sign email for EmailOctopus, in the site's redesign (January 2027 onward).

    python3 tools/email/monthly_eo.py 2027-01

Reads the month from assets/season-data.js (the same words as /this-season/) and writes:
  tools/email/out/monthly-<yyyy-mm>-emailoctopus.html   paste into EmailOctopus ("Code your own"). One email for the
                                                        whole list: each subscriber sees only their own sign's chapter,
                                                        chosen by the RisingSign field. "Not sure" (or anything else)
                                                        gets the collective reading and a link to /chart/.
  tools/email/out/monthly-<yyyy-mm>-preview-<sign>.html one subscriber's view, tags filled in, for checking.
EmailOctopus tags: {{FirstName}}, {{RisingSign}}, {{PreviewText}}, {{SenderInfo}}, {{UnsubscribeURL}}, {{RewardsURL}}.
Text-first HTML (no image-only email). Images: the lace trim, the paper texture and each sign's quote art, all hosted.
No em dashes in Ophi's own copy here; Bri's readings keep her punctuation.
"""
import html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import season_build as SB

SITE = 'https://ophibybri.com'
INK, RED, CREAM, CARD, GRAY, PAPER = '#161310', '#ef5334', '#ece7dc', '#fffdf8', '#6b655c', '#f2f1ee'
EL = {'fire': '#ef5334', 'earth': '#6f8c5b', 'air': '#a993d8', 'water': '#4f7fb0'}
TITLE = "'Modern Romance',Georgia,'Times New Roman',serif"
BODY = "'KIN668','Courier New',Courier,monospace"
LABEL = "'Moms Typewriter','Courier New',Courier,monospace"
HAND = "'Ophi Hand','Brush Script MT',cursive"
FONTS = ("@font-face{font-family:'Modern Romance';src:url(%(s)s/assets/fonts/modern-romance.woff2) format('woff2')}"
         "@font-face{font-family:'KIN668';src:url(%(s)s/assets/fonts/kin668.woff2) format('woff2')}"
         "@font-face{font-family:'Moms Typewriter';src:url(%(s)s/assets/fonts/moms-typewriter.woff2) format('woff2')}"
         "@font-face{font-family:'Ophi Hand';src:url(%(s)s/assets/fonts/hand/cedarville.woff2) format('woff2')}") % {'s': SITE}
GIFT_MONTHS = {'12'}   # the gift line runs in the holiday season only (Bri); add months here if she asks


def esc(t):
    return html.escape(str(t or ''), quote=False)


def rich(t):
    # KIN668 has no curly double quotes; straight ones read the same
    t = str(t or '').replace('\u201c', '"').replace('\u201d', '"')
    return re.sub(r'\*([^*]+)\*', r'<i>\1</i>', esc(t))


def chip(text, bg, size=13, color=INK, font=LABEL, spacing='2px', upper=True):
    return ('<span style="display:inline-block;background:%s;color:%s;font-family:%s;font-size:%dpx;letter-spacing:%s;%s'
            'padding:5px 10px 4px;line-height:1.2;">%s</span>'
            % (bg, color, font, size, spacing, 'text-transform:uppercase;' if upper else '', text))


def label(text, color=GRAY):
    return ('<div style="font-family:%s;font-size:11px;letter-spacing:3px;text-transform:uppercase;color:%s;">%s</div>'
            % (LABEL, color, text))


def paras(t, cap=True):
    out = []
    for i, p in enumerate(x.strip() for x in re.split(r'\n\s*\n', str(t or '')) if x.strip()):
        if p.startswith('[[') or p.startswith('## '):
            continue
        p = rich(p[2:] if p.startswith('~ ') else p)
        if i == 0 and cap:   # drop cap, as on the site
            p = ('<span style="float:left;font-family:%s;font-size:54px;line-height:46px;padding:4px 8px 0 0;color:%s;">%s</span>%s'
                 % (TITLE, INK, p[0], p[1:]))
        out.append('<p style="margin:0 0 15px;font-family:%s;font-size:15px;line-height:1.7;color:%s;">%s</p>' % (BODY, INK, p))
    return ''.join(out)


def card(inner):
    """Cream card, ink outline, hard ink shadow (the site's cards)."""
    return ('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0" style="border-right:6px solid %s;border-bottom:6px solid %s;">'
            '<tr><td style="background:%s;border:2px solid %s;padding:26px 26px 22px;">%s</td></tr></table>') % (INK, INK, CARD, INK, inner)


def rule(color=INK):
    return '<div style="border-top:1px solid %s;height:1px;font-size:0;line-height:0;margin:14px 0 16px;">&nbsp;</div>' % color


def sign_block(M, key, s, el, arch):
    c = (M.get('signs') or {}).get(s) or {}
    name = s.capitalize()
    mo = M['label'].split()[0]
    url = '%s/this-season/?m=%s#%s' % (SITE, key, s)   # the redesigned page; /yyyy/mm/ is only built after the month opens
    head = ('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid %s;"><tr>'
            '<td style="padding-top:10px;">%s</td>'
            '<td align="right" style="padding-top:10px;font-family:%s;font-size:12px;letter-spacing:3px;text-transform:uppercase;color:%s;">Rising &rarr;</td>'
            '</tr></table>') % (INK, chip(name, EL[el], size=24, font=TITLE, spacing='0', upper=False), LABEL, INK)
    arche = ('<div style="margin:10px 0 0;font-family:%s;font-size:11px;letter-spacing:3px;text-transform:uppercase;color:%s;">%s &#x2726; %s</div>'
             % (LABEL, INK, el, esc(arch)))
    title = c.get('title') or c.get('teaser')
    h = ('<div style="font-family:%s;font-size:32px;line-height:1.1;color:%s;margin:18px 0 18px;">%s</div>' % (TITLE, INK, rich(title))
         if title else '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>')
    q = c.get('quote') or {}
    quote = ''
    if q.get('img'):
        quote = ('<div style="text-align:center;padding:8px 0 4px;"><img src="%s/assets/season/%s/%s" width="400" alt="%s" '
                 'style="display:inline-block;width:400px;max-width:100%%;height:auto;border:0;font-family:Georgia,serif;font-style:italic;font-size:19px;color:%s;"></div>'
                 % (SITE, key, esc(re.sub(r'\.webp$', '.jpg', q['img'])), esc(str(q.get('text') or '').replace('*', '')), INK))
    more = ('<div style="margin:16px 0 0;font-family:%s;font-size:12px;letter-spacing:2px;text-transform:uppercase;">'
            '<a href="%s" style="color:%s;">Read it on the site &rarr;</a></div>' % (LABEL, url, INK))
    inner = head + arche + h + paras(c.get('body')) + quote + more
    return '<tr><td class="pad" style="padding:10px 40px 4px;">%s</td></tr>' % card(inner)


def collective_block(M, key):
    """For "Not sure": the month's collective reading and a way to find their rising sign."""
    P = M.get('post') or {}
    out = ['<div style="text-align:center;">%s</div>' % chip('The collective reading', RED),
           '<div style="font-family:%s;font-size:32px;line-height:1.1;color:%s;margin:16px 0 10px;text-align:center;">%s</div>' % (TITLE, INK, rich(P.get('title'))),
           '<div style="font-family:%s;font-size:14px;line-height:1.65;color:%s;text-align:center;">%s</div>' % (BODY, GRAY, rich(P.get('summary')))]
    if P.get('dates'):
        out.append(rule())
        out.append(label('Key dates', INK))
        rows = ''.join('<tr><td valign="top" style="padding:10px 12px 0 0;font-family:%s;font-size:20px;line-height:1.1;color:%s;white-space:nowrap;">%s</td>'
                       '<td style="padding:10px 0 0;font-family:%s;font-size:13px;line-height:1.6;color:%s;">%s</td></tr>'
                       % (TITLE, INK, esc(d['date']), BODY, INK, re.sub(r'^([^:]+:)', r'<b style="color:%s;">\1</b>' % RED, rich(d['text'])))
                       for d in P['dates'])
        out.append('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0">%s</table>' % rows)
        out.append('<div style="margin:10px 0 0;font-family:%s;font-size:10px;letter-spacing:2px;text-transform:uppercase;color:%s;">All times Pacific (Los Angeles)</div>' % (LABEL, GRAY))
    out.append(rule())
    # one idea per paragraph, its first sentence as the heading (the same split as the page)
    paras_ = [x.strip() for x in re.split(r'\n\s*\n', str(P.get('body') or '')) if x.strip() and not x.strip().startswith(('## ', '[['))]
    for n, p in enumerate(paras_):
        m = re.match(r'^(.+?[.?!])(\s|$)([\s\S]*)$', p)
        hd, rest = (m.group(1), m.group(3).strip()) if m else (p, '')
        if n == 0 and len(rest) < 80:
            out.append('<div style="font-family:%s;font-size:24px;line-height:1.2;color:%s;margin:0 0 16px;">%s</div>' % (TITLE, INK, rich(hd)))
            if rest:
                out.append(paras(rest, cap=False))
            continue
        out.append('<div style="font-family:%s;font-size:20px;line-height:1.25;color:%s;margin:18px 0 10px;"><span style="font-family:%s;font-size:11px;letter-spacing:2px;color:%s;">%02d&nbsp;&nbsp;</span>%s</div>'
                   % (TITLE, INK, LABEL, RED, n, rich(hd)))
        out.append(paras(rest, cap=False))
    C = M.get('closing') or {}
    if C.get('body'):
        out.append(rule())
        out.append('<div style="text-align:center;">%s</div>' % label('The takeaway'))
        out.append('<div style="font-family:%s;font-size:26px;line-height:1.15;color:%s;margin:10px 0 10px;text-align:center;">%s</div>' % (TITLE, INK, rich(C.get('title'))))
        out.append('<div style="font-family:%s;font-size:19px;line-height:1.4;color:%s;text-align:center;">%s</div>' % (TITLE, INK, rich(C['body'])))
    out.append(rule())
    out.append('<div style="font-family:%s;font-size:14px;line-height:1.65;color:%s;text-align:center;margin:0 0 14px;">'
               'Want your own chapter next month? Cast your chart to find your rising sign, then reply to this email with it.</div>' % (BODY, INK))
    out.append('<div style="text-align:center;">%s</div>' % button('Cast your chart', SITE + '/chart/'))
    return '<tr><td class="pad" style="padding:10px 40px 4px;">%s</td></tr>' % card(''.join(out))


def button(text, href):
    return ('<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;border-right:4px solid %s;border-bottom:4px solid %s;"><tr>'
            '<td style="background:%s;border:2px solid %s;"><a href="%s" style="display:inline-block;padding:14px 26px;font-family:%s;font-size:13px;letter-spacing:3px;'
            'text-transform:uppercase;color:%s;text-decoration:none;">%s &rarr;</a></td></tr></table>') % (RED, RED, INK, INK, href, LABEL, CREAM, text)


def page(M, key, signs_html, tags):
    mo, yr = M['label'].split()
    gift = ''
    if key[5:7] in GIFT_MONTHS:
        gift = ('<tr><td align="center" class="pad" style="padding:26px 44px 6px;"><div style="font-family:%s;font-size:14px;line-height:1.6;color:%s;margin-bottom:16px;">'
                'Still shopping? Gift a loved one their star power.</div>%s</td></tr>' % (BODY, INK, button('Gift a reading', SITE + '/book/#gift')))
    return TEMPLATE % dict(
        fonts=FONTS, mo=esc(mo), yr=esc(yr), site=SITE, ink=INK, red=RED, cream=CREAM, gray=GRAY, paper=PAPER,
        title=TITLE, body=BODY, lab=LABEL, hand=HAND, signs=signs_html, gift=gift,
        book=button('Book a reading', SITE + '/book/'),
        key_url='%s/this-season/?m=%s' % (SITE, key), **tags)


def build(key):
    D = SB.load(ROOT)
    M = D[key]
    blocks = [(s, sign_block(M, key, s, el, arch)) for s, el, gl, arch, tag in SB.SIGNS]
    coll = collective_block(M, key)
    cond = '\n'.join(('{%% if RisingSign == "%s" %%}' if i == 0 else '{%% elseif RisingSign == "%s" %%}') % s.capitalize() + '\n' + b
                     for i, (s, b) in enumerate(blocks))
    cond += '\n{% else %}\n' + coll + '\n{% endif %}'
    tags = dict(first='{{FirstName}}', pre='{{PreviewText}}', sender='{{SenderInfo}}', unsub='{{UnsubscribeURL}}', rewards='{{RewardsURL}}')
    out = os.path.join(ROOT, 'tools', 'email', 'out'); os.makedirs(out, exist_ok=True)
    main = page(M, key, cond, tags)
    open(os.path.join(out, 'monthly-%s-emailoctopus.html' % key), 'w', encoding='utf-8').write(main)
    prev = dict(first='Bri', pre='Your %s chapter by rising sign, from Bri.' % M['label'].split()[0],
                sender='Ophi by Bri, [sender address from EmailOctopus]', unsub='#', rewards='#')
    for s, b in blocks + [('not-sure', coll)]:
        open(os.path.join(out, 'monthly-%s-preview-%s.html' % (key, s)), 'w', encoding='utf-8').write(page(M, key, b, prev))
    assert '\u2014' not in TEMPLATE
    print('wrote tools/email/out/monthly-%s-emailoctopus.html and 13 previews' % key)


TEMPLATE = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="x-apple-disable-message-reformatting"><meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light">
<title>Your %(mo)s reading is here</title>
<style>%(fonts)s
body{margin:0;padding:0}a{color:%(ink)s}
@media (max-width:620px){.wrap{width:100%%!important}.pad{padding-left:16px!important;padding-right:16px!important}.mo{font-size:76px!important}}</style>
</head>
<body style="margin:0;padding:0;background:%(paper)s;">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;">%(pre)s&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;</div>
<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0" bgcolor="%(paper)s" background="%(site)s/assets/press/paper.webp" style="background:%(paper)s url(%(site)s/assets/press/paper.webp);background-size:1280px auto;"><tr><td align="center" style="padding:0 0 40px;">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;">

<tr><td bgcolor="%(ink)s" style="background:%(ink)s;padding:12px 24px 0;">
  <table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0"><tr>
    <td style="font-family:%(lab)s;font-size:10px;letter-spacing:2px;text-transform:uppercase;color:%(cream)s;">Welcome to Awakening Astrology</td>
    <td align="right" style="font-family:%(hand)s;font-size:15px;color:%(cream)s;">take what you need</td>
  </tr></table>
  <div style="border-top:1px solid #4a443d;height:1px;font-size:0;line-height:0;margin:10px 0 0;">&nbsp;</div>
  <div style="text-align:center;padding:16px 0 18px;"><a href="%(site)s/" style="text-decoration:none;color:%(cream)s;font-family:%(title)s;font-size:72px;line-height:1;letter-spacing:-1px;">Ophi</a>
  <div style="font-family:%(hand)s;font-size:18px;color:%(red)s;margin-top:2px;">by Bri</div></div>
</td></tr>
<tr><td style="line-height:0;font-size:0;"><img src="%(site)s/assets/email/lace.png" width="600" alt="" style="display:block;width:100%%;max-width:600px;height:auto;border:0;"></td></tr>

<tr><td class="pad" align="center" style="padding:30px 40px 6px;text-align:center;">
  <span style="display:inline-block;background:%(red)s;color:%(ink)s;font-family:%(title)s;font-size:18px;padding:6px 12px 5px;">In the sky right now</span>
  <div class="mo" style="font-family:%(title)s;font-size:96px;line-height:1;letter-spacing:-2px;color:%(ink)s;margin:14px 0 6px;"><a href="%(key_url)s" style="color:%(ink)s;text-decoration:none;">%(mo)s</a></div>
  <div style="font-family:%(lab)s;font-size:15px;letter-spacing:3px;color:%(ink)s;"><span style="border-bottom:2px solid %(ink)s;padding-bottom:2px;">%(yr)s</span></div>
</td></tr>

<tr><td class="pad" style="padding:26px 44px 14px;font-family:%(body)s;font-size:15px;line-height:1.65;color:%(ink)s;">Hi %(first)s, here&#x2019;s your chapter for %(mo)s.</td></tr>

%(signs)s

<tr><td align="center" class="pad" style="padding:34px 44px 6px;">
  <div style="font-family:%(body)s;font-size:14px;line-height:1.6;color:%(ink)s;margin-bottom:16px;">Want to go deeper than your rising sign?</div>
  %(book)s
</td></tr>
%(gift)s
<tr><td class="pad" style="padding:30px 44px 10px;font-family:%(body)s;font-size:15px;line-height:1.6;color:%(ink)s;">
  Until next month,<div style="font-family:%(hand)s;font-size:30px;line-height:1.2;margin-top:8px;color:%(ink)s;">Bri&#9733;</div>
</td></tr>

<tr><td class="pad" style="padding:22px 44px 0;">
  <table role="presentation" width="100%%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:3px double %(ink)s;padding-top:16px;font-family:%(body)s;font-size:12px;line-height:1.75;color:%(gray)s;text-align:center;">
    <span style="font-family:%(title)s;font-size:22px;color:%(ink)s;">Ophi</span> <span style="font-family:%(hand)s;font-size:14px;color:%(red)s;">by Bri</span><br>
    <span style="font-family:%(lab)s;letter-spacing:2px;text-transform:uppercase;font-size:10px;">Awakening Astrology</span><br>
    <a href="%(site)s/" style="color:%(ink)s;">ophibybri.com</a> &nbsp;&#x2726;&nbsp; <a href="https://www.instagram.com/brigodard/" style="color:%(ink)s;">@brigodard</a> &nbsp;&#x2726;&nbsp; <a href="mailto:hello@ophibybri.com" style="color:%(ink)s;">hello@ophibybri.com</a><br><br>
    You&#x2019;re receiving this because you signed up for the monthly reading at ophibybri.com.<br>
    %(sender)s<br>
    <a href="%(unsub)s" style="color:%(ink)s;">Unsubscribe</a> &nbsp;&#x2726;&nbsp; <a href="%(site)s/privacy/" style="color:%(ink)s;">Privacy</a><br>
    Reflective, spiritual guidance. Not a substitute for therapy or medical advice.<br><br>
    <a href="%(rewards)s" style="color:%(gray)s;font-size:11px;">Powered by EmailOctopus</a>
  </td></tr></table>
</td></tr>

</table></td></tr></table>
</body></html>
'''

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else SB.this_month())
