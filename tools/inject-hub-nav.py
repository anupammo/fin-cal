"""Add a highlighted 'Money Hub' link as the first item of the main navbar on every page. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ANCHOR = re.compile(r'<ul class="navbar-nav ms-auto[^"]*">')
LABEL = {'en': 'Money Hub', 'hi': 'मनी हब', 'bn': 'মানি হাব'}
n = 0
for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    lang = f.split('/')[0] if '/' in f else 'en'
    h = open(f, encoding='utf-8', newline='').read()
    hub = '/money-hub' if lang == 'en' else '/' + lang + '/money-hub'
    if lang != 'en':
        # Hindi and Bengali pages link to the hub in their own language (the "English" menu item stays).
        h2 = re.sub(r'href="/money-hub"(?!>English)', 'href="' + hub + '"', h)
        if f.endswith('/money-hub.html'):
            h2 = h2.replace('ng-nav-hub" href="' + hub + '">', 'ng-nav-hub" href="' + hub + '" aria-current="page">')
        if h2 != h:
            h = h2
            open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
    m = ANCHOR.search(h)
    if not m or 'ng-nav-hub' in h:
        continue
    cur = ' aria-current="page"' if f.endswith('money-hub.html') else ''
    item = (m.group(0) + '\n                            <li class="nav-item"><a class="nav-link ng-nav-hub" href="' + hub + '"' + cur + '>'
            '<span class="ng-nav-hub-dot" aria-hidden="true"></span>' + LABEL[lang] + '</a></li>')
    h = h[:m.start()] + item + h[m.end():]
    open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
print('hub nav added or localized on', n, 'pages')
