"""Batch 8: add the HDFC, ICICI, Axis, Kotak, Canara and IDBI FD calculators to menus, home pages and the existing
bank FD pages. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

BANKS = [('hdfc', 'HDFC'), ('icici', 'ICICI'), ('axis', 'Axis'), ('kotak', 'Kotak'), ('canara', 'Canara'), ('idbi', 'IDBI')]
WORD = {'en': 'FD Calculator', 'hi': 'FD कैलकुलेटर', 'bn': 'FD ক্যালকুলেটর'}
LEAD = {'en': 'Other bank FD calculators', 'hi': 'दूसरे बैंकों के FD कैलकुलेटर', 'bn': 'অন্য ব্যাংকের FD ক্যালকুলেটর'}
OLD = ['sbi', 'pnb', 'bob', 'boi', 'ubi', 'fixed-deposit']
counts = {}


def bump(k):
    counts[k] = counts.get(k, 0) + 1


for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    lang = f.split('/')[0] if '/' in f else 'en'
    pre = '' if lang == 'en' else f'/{lang}/'
    h = open(f, encoding='utf-8', newline='').read(); o = h
    after = 'ubi-fd-calculator'
    for k, n in BANKS:
        s = f'{k}-fd-calculator'
        if f'dropdown-item" href="{s}"' not in h:
            m = re.search(r'\n(\s*)<li><a class="dropdown-item" href="' + after + r'">[^<]*</a></li>', h)
            if m:
                h = h[:m.end()] + f'\n{m.group(1)}<li><a class="dropdown-item" href="{s}">{n} {WORD[lang]}</a></li>' + h[m.end():]; bump('menu')
        after = s
    # an older guard let this paragraph pile up on every run; keep one copy
    h = re.sub(r'(\n[ \t]*<p><b>(?:Other bank FD calculators|दूसरे बैंकों के FD कैलकुलेटर|অন্য ব্যাংকের FD ক্যালকুলেটর):</b>[^\n]*</p>)(?:\n[ \t]*<p><b>[^<]*FD[^<]*:</b>[^\n]*</p>)+', r'\1', h)
    base = os.path.basename(f)[:-5]
    body = re.sub(r'<li><a class="dropdown-item"[^\n]*', '', h)
    if base.replace('-fd-calculator', '') in OLD and 'hdfc-fd-calculator"' not in body and 'bank-fd-calculator#hdfc' not in body:
        links = ' · '.join(f'<a href="{pre}{k}-fd-calculator">{n} FD</a>' for k, n in BANKS)
        if lang == 'en':
            m = re.search(r'\n(\s*)<h2 class="h4 mb-3">Free [A-Z ]*FD Calculator Conclusion:</h2>', h)
            if m:
                h = h[:m.start()] + f'\n{m.group(1)}<p><b>{LEAD[lang]}:</b> {links}</p>' + h[m.start():]; bump('related')
        else:
            m = re.search(r'(<h2>(ये कैलकुलेटर भी काम आएँगे|এই ক্যালকুলেটরগুলোও কাজে লাগবে)</h2>\s*<p>)(.*?)(</p>)', h, re.S)
            if m:
                h = h[:m.start(4)] + ' · ' + links + h[m.start(4):]; bump('related')
    if f == 'index.html' and 'stretched-link" href="hdfc-fd-calculator"' not in h and 'stretched-link" href="/bank-fd-calculator#hdfc"' not in h:
        anchor = '            <h2 class="h4 mb-3">New &amp; updated for FY 2026-27</h2>\n            <div class="row g-3">\n'
        card = '''                <div class="col-lg-3 col-md-4 col-6">
                    <div class="card shadow-sm h-100 p-3 border-0">
                        <h3 class="card-title h6 mb-1"><a class="stretched-link" href="hdfc-fd-calculator">Bank FD calculators</a></h3>
                        <p class="small text-muted mb-0">HDFC · ICICI · Axis · Kotak · Canara · IDBI</p>
                    </div>
                </div>
'''
        if anchor in h:
            h = h.replace(anchor, anchor + card, 1); bump('home')
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); bump('files')
print(counts)

# Hindi/Bengali bank pages use link chips under the related heading.
CW = {'hi': 'FD कैलकुलेटर', 'bn': 'FD ক্যালকুলেটর'}
for lang in ['hi', 'bn']:
    for b in OLD:
        f = f'{lang}/{b}-fd-calculator.html'
        if not os.path.exists(f):
            continue
        h = open(f, encoding='utf-8', newline='').read()
        if f'ng-chip" href="/{lang}/hdfc-fd-calculator"' in h:
            continue
        m = re.search(r'(<h2>(ये कैलकुलेटर भी काम आएँगे|এই ক্যালকুলেটরগুলোও কাজে লাগবে)</h2>\s*<div class="d-flex flex-wrap gap-2">.*?)(</div>)', h, re.S)
        if m:
            chips = ''.join(f'<a class="ng-chip" href="/{lang}/{k}-fd-calculator">{n} {CW[lang]}</a>' for k, n in BANKS)
            open(f, 'w', encoding='utf-8', newline='').write(h[:m.start(3)] + chips + h[m.start(3):]); bump('chips')
print(counts)
