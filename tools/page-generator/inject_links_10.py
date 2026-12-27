"""Add the HDFC, ICICI, Axis, Kotak, Canara and IDBI RD calculators to menus and the existing RD pages. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BANKS = [('hdfc', 'HDFC'), ('icici', 'ICICI'), ('axis', 'Axis'), ('kotak', 'Kotak'), ('canara', 'Canara'), ('idbi', 'IDBI')]
WORD = {'en': 'RD Calculator', 'hi': 'RD कैलकुलेटर', 'bn': 'RD ক্যালকুলেটর'}
LEAD = 'Other bank RD calculators'
OLD = ['sbi', 'pnb', 'bob', 'boi', 'ubi', 'rd', 'post-office-rd']
counts = {}
def bump(k): counts[k] = counts.get(k, 0) + 1
for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    lang = f.split('/')[0] if '/' in f else 'en'
    pre = '' if lang == 'en' else f'/{lang}/'
    h = open(f, encoding='utf-8', newline='').read(); o = h
    after = 'ubi-rd-calculator'
    for k, n in BANKS:
        s = f'{k}-rd-calculator'
        if f'dropdown-item" href="{s}"' not in h:
            m = re.search(r'\n(\s*)<li><a class="dropdown-item" href="' + after + r'">[^<]*</a></li>', h)
            if m:
                h = h[:m.end()] + f'\n{m.group(1)}<li><a class="dropdown-item" href="{s}">{n} {WORD[lang]}</a></li>' + h[m.end():]; bump('menu')
        after = s
    base = os.path.basename(f)[:-5]
    if base in [b + '-calculator' if b in ('rd', 'post-office-rd') else b + '-rd-calculator' for b in OLD]:
        body = re.sub(r'<li><a class="dropdown-item"[^\n]*', '', h)
        if f'{pre}hdfc-rd-calculator"' not in body and 'bank-rd-calculator#hdfc' not in body:
            links = ' · '.join(f'<a href="{pre}{k}-rd-calculator">{n} RD</a>' for k, n in BANKS)
            if lang == 'en':
                m = re.search(r'\n(\s*)<h2 class="h4 mb-3">Free [A-Za-z ]*RD Calculator Conclusion:</h2>', h)
                if m:
                    h = h[:m.start()] + f'\n{m.group(1)}<p><b>{LEAD}:</b> {links}</p>' + h[m.start():]; bump('related')
            else:
                m = re.search(r'(<h2>(ये कैलकुलेटर भी काम आएँगे|এই ক্যালকুলেটরগুলোও কাজে লাগবে)</h2>\s*<div class="d-flex flex-wrap gap-2">.*?)(</div>)', h, re.S)
                if m:
                    chips = ''.join(f'<a class="ng-chip" href="/{lang}/{k}-rd-calculator">{n} {WORD[lang]}</a>' for k, n in BANKS)
                    h = h[:m.start(3)] + chips + h[m.start(3):]; bump('chips')
                else:
                    m = re.search(r'(<h2>(ये कैलकुलेटर भी काम आएँगे|এই ক্যালকুলেটরগুলোও কাজে লাগবে)</h2>\s*<p>)(.*?)(</p>)', h, re.S)
                    if m:
                        h = h[:m.start(4)] + ' · ' + links + h[m.start(4):]; bump('related-p')
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); bump('files')
print(counts)
