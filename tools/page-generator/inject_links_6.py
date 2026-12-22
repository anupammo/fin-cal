"""Add the NPS vs PPF vs EPF comparison (all languages) and the Bengali income tax calculator to menus and
home pages. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

CMP = 'nps-vs-ppf-vs-epf-calculator'
NAME = {'en': 'NPS vs PPF vs EPF', 'hi': 'NPS बनाम PPF बनाम EPF', 'bn': 'NPS বনাম PPF বনাম EPF'}
BLURB = {'en': 'Which builds more, and what is tax-free', 'hi': 'किसमें ज़्यादा बनेगा, क्या टैक्स-फ़्री।', 'bn': 'কোনটায় বেশি জমবে, কী করমুক্ত।'}
TAX_BN = ('income-tax-calculator', 'আয়কর ক্যালকুলেটর', 'নতুন বনাম পুরনো ব্যবস্থায় কত কর।')
counts = {}


def bump(k):
    counts[k] = counts.get(k, 0) + 1


for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    lang = f.split('/')[0] if '/' in f else 'en'
    h = open(f, encoding='utf-8', newline='').read(); o = h
    if f'dropdown-item" href="{CMP}"' not in h:
        m = re.search(r'\n(\s*)<li><a class="dropdown-item" href="national-pension-system-nps-calculator">[^<]*</a></li>', h)
        if m:
            h = h[:m.end()] + f'\n{m.group(1)}<li><a class="dropdown-item" href="{CMP}">{NAME[lang]}</a></li>' + h[m.end():]; bump('menu')
    if lang == 'en' and f'nav-link" href="{CMP}"' not in h:
        m = re.search(r'\n(\s*)<li class="nav-item"><a class="nav-link" href="advance-tax-calculator">[^<]*</a></li>', h)
        if m:
            h = h[:m.end()] + f'\n{m.group(1)}<li class="nav-item"><a class="nav-link" href="{CMP}">NPS vs PPF vs EPF Calculator</a></li>' + h[m.end():]; bump('footer')
    if lang == 'bn' and 'dropdown-item" href="income-tax-calculator"' not in h:
        m = re.search(r'\n(\s*)<li><a class="dropdown-item" href="hra-calculator">[^<]*</a></li>', h)
        if m:
            h = h[:m.end()] + f'\n{m.group(1)}<li><a class="dropdown-item" href="income-tax-calculator">{TAX_BN[1]}</a></li>' + h[m.end():]; bump('bn-tax')
    if f == 'index.html' and f'stretched-link" href="{CMP}"' not in h:
        anchor = '            <h2 class="h4 mb-3">New &amp; updated for FY 2026-27</h2>\n            <div class="row g-3">\n'
        h = h.replace(anchor, anchor + f'''                <div class="col-lg-3 col-md-4 col-6">
                    <div class="card shadow-sm h-100 p-3 border-0">
                        <h3 class="card-title h6 mb-1"><a class="stretched-link" href="{CMP}">NPS vs PPF vs EPF</a></h3>
                        <p class="small text-muted mb-0">{BLURB['en']}</p>
                    </div>
                </div>
''', 1); bump('home')
    if lang != 'en' and os.path.basename(f) == 'index.html' and f'href="/{lang}/{CMP}"' not in h:
        m = re.search(r'(<section class="my-5" id="salary-tax">.*?<div class="row g-3 mb-2">)', h, re.S)
        if m:
            items = [(CMP, NAME[lang], BLURB[lang])] + ([TAX_BN] if lang == 'bn' else [])
            cs = ''.join(f'''
                        <div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="/{lang}/{s}">
                            <div class="card-body"><h3 class="h6 mb-1">{n}</h3><p class="small text-body-secondary mb-0">{b}</p></div></a></div>''' for s, n, b in items)
            h = h[:m.end()] + cs + h[m.end():]; bump('home-' + lang)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); bump('files')
print(counts)
