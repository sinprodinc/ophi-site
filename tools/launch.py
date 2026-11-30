"""Publishes the redesign (Bri, 27 Nov 2026).

build.py still builds the old pages from src/ first (so the monthly This Season job keeps working), then calls run():
each new page in draft-*/ is copied to its real address, with
- the old page's search tags (title, description, canonical, link previews, structured data, Pinterest tag),
- links to /draft-*/ pointed at the real addresses,
- the "noindex" tag and the preview-only click script removed,
- the mock newsletter box swapped for the real EmailOctopus form (same form as src/partials/signup.html).

To change a page, edit its draft (or its generator in tools/drafts/), then run python3 build.py.
"""
import os, re, hashlib

PAGES = {                       # draft folder -> published file
    'draft-home':   'index.html',
    'draft-how':    'readings/index.html',
    'draft-book':   'book/index.html',
    'draft-chart':  'chart/index.html',
    'draft-season': 'this-season/index.html',
    'draft-about':  'about/index.html',      # Bri, 28 Nov 2026
}
PATHS = {'/draft-home/': '/', '/draft-how/': '/readings/', '/draft-book/': '/book/',
         '/draft-chart/': '/chart/', '/draft-season/': '/this-season/', '/draft-about/': '/about/'}
FORM_ID = '246a440a-d889-11f1-b4fe-036fb995253d'   # EmailOctopus form "Basic"

# Bri, 29 Nov 2026: the Music chip, a play sign in a coral ring so people notice it; it turns to a pause sign while playing
MUSIC_BTN = ('<button type="button" id="music" class="mu" aria-pressed="false" aria-label="Play music">'
             '<svg class="mu-play" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 .8l7 4.2-7 4.2z"/></svg>'
             '<svg class="mu-pause" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 1h2.2v8H2zM5.8 1H8v8H5.8z"/></svg>'
             '<span>Music</span></button>')
MUSIC_HEAD = ('<script src="/assets/music.js?v={MV}" data-ophi-music></script>\n'
              '<style data-ophi-music>'
              '.masthead nav button#music.mu{display:inline-flex;align-items:center;gap:7px;padding:5px 13px 4px;border:1.5px solid #ef5334;border-radius:999px;opacity:1;color:var(--cream,#f2f1ee);line-height:1.2;transition:background .2s,color .2s,box-shadow .2s}'
              '.masthead nav button#music.mu:hover,.masthead nav button#music.mu:focus-visible{background:#ef5334;color:#161310;border-color:#ef5334}'
              '.masthead nav button#music.mu:hover svg{fill:#161310}'
              '.masthead nav button#music.mu svg{width:9px;height:9px;fill:#ef5334;flex:none;transition:fill .2s}'
              '.masthead nav button#music.mu .mu-pause{display:none}'
              '.masthead nav button#music.mu[aria-pressed=true] .mu-play{display:none}.masthead nav button#music.mu[aria-pressed=true] .mu-pause{display:block}'
              '.masthead nav button#music.mu[aria-pressed=true]{color:#ef5334}'
              '@keyframes mu-ring{0%,70%,100%{box-shadow:0 0 0 0 rgba(239,83,52,0)}80%{box-shadow:0 0 0 5px rgba(239,83,52,.28)}}'
              '.masthead nav button#music.mu[aria-pressed=false]{animation:mu-ring 4.5s ease-out 1.5s infinite}'
              '.masthead nav button#music.mu.mu-wait{animation-duration:1.8s}'
              '@media (prefers-reduced-motion:reduce){.masthead nav button#music.mu{animation:none!important}}'
              '</style>')

# Search tags carried over from the old page at the same address.
SEO = re.compile(r'<title>[^<]*</title>|<meta name="description"[^>]*>|<meta name="p:domain_verify"[^>]*>|'
                 r'<link rel="canonical"[^>]*>|<meta property="og:[^>]*>|<meta name="twitter:[^>]*>|'
                 r'<link rel="apple-touch-icon"[^>]*>|<script type="application/ld\+json">.*?</script>', re.S)

NEWS_CSS = ('<style>/* newsletter: the real EmailOctopus form inside the new paper sheet */'
            '.news .ophi-signup{width:100%;margin:6px 0 0}'
            '.news .ophi-signup .su-card{display:block;padding:0;background:none;border:0;box-shadow:none}'
            '.news .ophi-signup .su-legal{margin-top:10px;font-size:10.5px}'
            # Bri, 28 Nov: the open rising-sign list sits above the small print under the form
            '.news .ophi-signup{z-index:3}'
            # Bri, 28 Nov: black fields with a coral cursor and a black drop-down, like the Cast Your Chart form
            'html body .news .ophi-signup .su-form.su-form.su-form input.form-control,html body .news .ophi-signup .su-form.su-form.su-form [class*="_select-input_"]{background-color:#161310!important;color:#f5f1e8!important;'
            'border-color:#161310!important;caret-color:#ef5334!important;color-scheme:dark}'
            'html body .news .ophi-signup .su-form.su-form.su-form input.form-control::placeholder,html body .news .ophi-signup .su-form.su-form.su-form [class*="_search_"]::placeholder{color:rgba(245,241,232,.55)!important}'
            'html body .news .ophi-signup .su-form.su-form.su-form [class*="_select-input_"] *{color:#f5f1e8!important;caret-color:#ef5334!important}'
            'html body .news .ophi-signup .su-form.su-form.su-form [class*="_select-input_"] svg,html body .news .ophi-signup .su-form.su-form.su-form [class*="_select-wrapper_"] svg{color:#f5f1e8!important;stroke:#f5f1e8!important}'
            'html body .news .ophi-signup .su-form.su-form.su-form input[class*="_search_"]{background:transparent!important;color:#f5f1e8!important;caret-color:#ef5334!important}'
            'html body .news .ophi-signup .su-form.su-form.su-form [class*="_options_"]{background:#161310!important;border-color:#161310!important}'
            'html body .news .ophi-signup .su-form.su-form.su-form [class*="_option_"]{background:#161310!important;color:#f5f1e8!important}'
            'html body .news .ophi-signup .su-form.su-form.su-form [class*="_option_"][class*="_highlight_"],html body .news .ophi-signup .su-form.su-form.su-form [class*="_option_"]:hover{background:#2e2924!important;color:#fff!important}'
            'html body .news .ophi-signup .su-form.su-form.su-form input.form-control:focus,html body .news .ophi-signup .su-form.su-form.su-form [class*="_focus_"] [class*="_select-input_"]{outline:2px solid #ef5334!important;outline-offset:2px}'
            'html body .news .ophi-signup .su-form.su-form.su-form [class*="_placeholder_"]{color:rgba(245,241,232,.55)!important}'
            'html body .news .ophi-signup .su-form.su-form.su-form [class*="_content_"],html body .news .ophi-signup .su-form.su-form.su-form [class*="_chevron_"]{color:#f5f1e8!important}'
            'html body .news .ophi-signup .su-form.su-form.su-form input.form-control:focus,html body .news .ophi-signup .su-form.su-form.su-form [role=combobox]:focus [class*="_select-input_"],html body .news .ophi-signup .su-form.su-form.su-form [role=combobox][aria-expanded=true] [class*="_select-input_"]{background-color:#161310!important}'
            # Bri, 28 Nov: breathing room around the legal line; no graphics on or near it
            '.news img.deco[style*="top:70%"],.news img.deco[style*="top:74%"]{display:none!important}'
            '@media(max-width:1100px){.news img.deco[style*="bottom:"]{display:none!important}}'
            '.news .ophi-signup .su-legal{position:relative;z-index:5;margin:22px auto 0!important;padding:12px 8px;max-width:52ch}'
            '.news .fine{position:relative;z-index:5;padding:6px 8px 0}'
            '</style>')

NEWS_JS = ('<script>/* Bri, 28 Nov 2026: ophibybri.com/#newsletter lands on the sign-up, and the address shows #newsletter while you are there */'
           '(function(){var n=document.getElementById("newsletter");if(!n||!window.history||!history.replaceState)return;'
           'var want=location.hash==="#newsletter",base=location.pathname+location.search;'
           'function land(){n.scrollIntoView({block:"start"});}'
           'function watch(){if(!("IntersectionObserver" in window))return;new IntersectionObserver(function(es){es.forEach(function(e){'
           'if(e.isIntersecting&&e.intersectionRatio>=.35){if(location.hash!=="#newsletter")history.replaceState(history.state,"",base+"#newsletter");}'
           'else if(!e.isIntersecting&&location.hash==="#newsletter"){history.replaceState(history.state,"",base);}});},{threshold:[0,.35,.6]}).observe(n);}'
           'if(want){land();addEventListener("load",function(){land();setTimeout(land,800);setTimeout(function(){land();setTimeout(watch,400);},2000);});}else watch();'
           'addEventListener("hashchange",function(){if(location.hash==="#newsletter")land();});'
           '})();</script>')


def news_form(v):
    return ('<div class="ophi-signup su-news" id="signup-news"><div class="su-card">'
            '<div class="su-form"><script async src="https://eomail5.com/form/%s.js" data-form="%s"></script></div>'
            '<p class="su-legal">This site is protected by reCAPTCHA and the Google '
            '<a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Privacy Policy</a> and '
            '<a href="https://policies.google.com/terms" target="_blank" rel="noopener noreferrer">Terms of Service</a> apply.</p>'
            '</div></div>\n<link rel="stylesheet" href="/assets/signup.css?v=%s">\n'
            '<script src="/assets/signup.js?v=%s" defer></script>' % (FORM_ID, FORM_ID, v, v))


def run(root):
    rd = lambda p: open(os.path.join(root, p), encoding='utf-8').read()
    v = hashlib.sha1((rd('assets/signup.css') + rd('assets/signup.js')).encode()).hexdigest()[:8]
    mv = hashlib.sha1(rd('assets/music.js').encode()).hexdigest()[:8]
    mov = hashlib.sha1(rd('assets/motion.js').encode()).hexdigest()[:8]
    for draft, out in PAGES.items():
        new = rd(draft + '/index.html')
        old = rd(out) if os.path.exists(os.path.join(root, out)) else ''
        # 1. search tags: drop the draft's own, take the old page's (the chart draft keeps its own if there is no old page)
        tags = SEO.findall(old) if old else []
        if tags:
            new = SEO.sub('', new)
            head = '\n'.join(tags)
            new = new.replace('</head>', head + '\n</head>', 1)
        new = re.sub(r'<meta name="robots" content="noindex, nofollow">\n?', '', new)
        new = re.sub(r'<div class="draftnote[^>]*>[^<]*</div>\n?', '', new)   # the "Draft, not live" label
        # 2. preview-only click script
        new = re.sub(r'<script>/\* Preview only \(27 Nov 2026\).*?</script>\n?', '', new, flags=re.S)
        # 3. links to the drafts -> real addresses
        for a, b in PATHS.items():
            new = new.replace('"%s' % a, '"%s' % b)
        # 3b. Bri, 29 Nov 2026: the music is run by assets/music.js on every page (it keeps playing from page to page),
        #     so the pages' own Music click handlers and <audio> tags come out, and the Music chip gets its play sign
        #     and coral ring. (Before this, some pages had the handler twice, so one click started and stopped it.)
        mus = re.compile(r"\n  var tune=document\.getElementById\('tune'\), mb=document\.getElementById\('music'\);\n  mb\.addEventListener\('click',function\(\)\{[^\n]*\}\);")
        new = mus.sub('', new)
        assert "getElementById('tune')" not in new, draft + ': old Music handler left'
        new = re.sub(r'<audio id="tune"[^>]*></audio>\n?', '', new)
        new, n = re.subn(r'<button type="button" id="music" aria-pressed="false">Music</button>', MUSIC_BTN, new)
        assert n == 1, draft + ': Music button not found'
        new = new.replace('<meta name="viewport"', MUSIC_HEAD.replace('{MV}', mv) + '\n<meta name="viewport"', 1)
        assert 'data-ophi-music' in new, draft + ': music script not added'
        new = new.replace('src="/assets/motion.js"', 'src="/assets/motion.js?v=%s"' % mov)
        # 4. the newsletter box: the real form in place of the mock-up
        mock = re.compile(r'<form onsubmit="event\.preventDefault\(\);this\.querySelector\(\'button\'\)\.textContent=\'Draft: not connected yet\'">.*?</form>', re.S)
        if mock.search(new):
            new = mock.sub(lambda m: news_form(v), new, count=1)
            new = new.replace('</head>', NEWS_CSS + '\n</head>', 1)
            new = new.replace('</body>', NEWS_JS + '\n</body>', 1)
        assert 'Draft: not connected yet' not in new, draft + ': mock form left'
        assert 'draftnote"' not in new and 'not live<' not in new, draft + ': draft label left'
        assert '/draft-' not in new, draft + ': draft link left'
        p = os.path.join(root, out); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8').write(new)
    print('launch: published', ', '.join(PAGES.values()))
