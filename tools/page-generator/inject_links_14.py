"""Add the ELSS calculator (p_elss.py) to menus, the English footer, the home pages and the "Related calculators"
lines of the SIP, step-up SIP, 80C, PPF and NSC pages, in English, Hindi and Bengali. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

S = 'elss-calculator'
IDX = {'en': 0, 'hi': 1, 'bn': 2}
NAME = ('ELSS Calculator', 'ELSS कैलकुलेटर', 'ELSS ক্যালকুলেটর')
BLURB = ('SIP, 80C tax saved and the 3-year lock-in', 'SIP, 80C में बचा टैक्स और 3 साल का लॉक-इन।', 'SIP, 80C-তে বাঁচা কর আর 3 বছরের লক-ইন।')
AFTER = 'step-up-sip-calculator'          # menu item the new one goes after
RELATED = {'systematic-investment-plan-sip-return-calculator', 'step-up-sip-calculator', '80c-tax-saving-calculator',
           'ppf-calculator', 'national-savings-certificate-nsc-calculator', 'lumpsum-calculator-online'}
# the links under the heading are a <p> line, a <ul> list or a row of chips
HEAD = r'<h2>(?:Related calculators|ये कैलकुलेटर भी काम आएँगे|এই ক্যালকুলেটরগুলোও কাজে লাগবে|Related Calculators)</h2>\s*'
REL = [(re.compile(HEAD + r'<p>(.*?)(</p>)', re.S), ' · <a href="{h}">{n}</a>'),
       (re.compile(HEAD + r'<ul>(.*?)(</ul>)', re.S), '<li><a href="{h}">{n}</a></li>'),
       (re.compile(HEAD + r'<div class="d-flex flex-wrap gap-2">(.*?)(</div>)', re.S), '<a class="ng-chip" href="{h}">{n}</a>')]
c = {}


def bump(k):
    c[k] = c.get(k, 0) + 1


for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    lang = f.split('/')[0] if '/' in f else 'en'
    if not os.path.exists(S + '.html' if lang == 'en' else f'{lang}/{S}.html'):
        continue
    h = open(f, encoding='utf-8', newline='').read(); o = h
    if f'dropdown-item" href="{S}"' not in h:
        m = re.search(r'\n(\s*)<li><a class="dropdown-item" href="' + AFTER + r'">[^<]*</a></li>', h)
        if m:
            h = h[:m.end()] + f'\n{m.group(1)}<li><a class="dropdown-item" href="{S}">{NAME[IDX[lang]]}</a></li>' + h[m.end():]; bump('menu')
    if lang == 'en' and f'nav-link" href="{S}"' not in h:
        m = re.search(r'\n(\s*)<li class="nav-item"><a class="nav-link" href="' + AFTER + r'">[^<]*</a></li>', h)
        if m:
            h = h[:m.end()] + f'\n{m.group(1)}<li class="nav-item"><a class="nav-link" href="{S}">{NAME[0]}</a></li>' + h[m.end():]; bump('footer')
    base = os.path.basename(f)[:-5]
    if base in RELATED:
        pre = '' if lang == 'en' else f'/{lang}/'
        for rx, tpl in REL:
            m = rx.search(h)
            if m:
                if f'{S}"' not in m.group(1):
                    h = h[:m.start(2)] + tpl.format(h=pre + S, n=NAME[IDX[lang]]) + h[m.start(2):]; bump('related')
                break
    if f == 'index.html' and f'stretched-link" href="{S}"' not in h:
        m = re.search(r'<div class="col-lg-3 col-md-4 col-6">\s*<div class="card shadow-sm h-100 p-3 border-0">\s*'
                      r'<h3 class="card-title h6 mb-1"><a class="stretched-link" href="advance-tax-calculator">.*?</div>\s*</div>\n', h, re.S)
        if m:
            h = h[:m.end()] + f'''                <div class="col-lg-3 col-md-4 col-6">
                    <div class="card shadow-sm h-100 p-3 border-0">
                        <h3 class="card-title h6 mb-1"><a class="stretched-link" href="{S}">{NAME[0]}</a></h3>
                        <p class="small text-muted mb-0">{BLURB[0]}</p>
                    </div>
                </div>
''' + h[m.end():]; bump('home')
    if lang != 'en' and base == 'index' and f'href="/{lang}/{S}"' not in h:
        anchor = {'hi': '80c-tax-saving-calculator', 'bn': 'old-vs-new-tax-regime-calculator'}[lang]
        m = re.search(r'\n(\s*)<div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="/'
                      + lang + '/' + anchor + r'">\s*<div class="card-body">.*?</div></a></div>', h, re.S)
        if m:
            h = h[:m.end()] + (f'\n{m.group(1)}<div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="/{lang}/{S}">'
                               f'\n{m.group(1)}    <div class="card-body"><h3 class="h6 mb-1">{NAME[IDX[lang]]}</h3><p class="small text-body-secondary mb-0">{BLURB[IDX[lang]]}</p></div></a></div>') + h[m.end():]
            bump('home-' + lang)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); bump('files')
print('elss links', c)
