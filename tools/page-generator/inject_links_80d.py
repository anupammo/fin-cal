"""Section 80D health insurance calculator (p_80d.py) in the menus (after the 80C planner), the English footer and
the related-calculator lines of the tax-saving pages, in English, Hindi and Bengali. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

SLUG = 'health-insurance-80d-calculator'
AFTER = '80c-tax-saving-calculator'
NAME = {'en': 'Section 80D Health Insurance Calculator', 'hi': 'धारा 80D हेल्थ इंश्योरेंस कैलकुलेटर',
        'bn': 'ধারা 80D স্বাস্থ্য বিমা ক্যালকুলেটর'}
SHORT = {'en': 'Section 80D (health insurance)', 'hi': 'धारा 80D (हेल्थ इंश्योरेंस)', 'bn': 'ধারা 80D (স্বাস্থ্য বিমা)'}
RELATED = ['80c-tax-saving-calculator', 'income-tax-calculator', 'old-vs-new-tax-regime-calculator',
           'pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator']
REL_H2 = r'(<h2>(?:Related calculators|ये कैलकुलेटर भी काम आएँगे|এই ক্যালকুলেটরগুলোও কাজে লাগবে|Related Calculators)</h2>\s*<p>)(.*?)(</p>)'
counts = {}


def bump(k):
    counts[k] = counts.get(k, 0) + 1


for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    lang = f.split('/')[0] if '/' in f else 'en'
    if not os.path.exists(SLUG + '.html' if lang == 'en' else f'{lang}/{SLUG}.html'):
        continue
    h = open(f, encoding='utf-8', newline='').read(); o = h
    if f'dropdown-item" href="{SLUG}"' not in h:
        m = re.search(r'\n(\s*)<li><a class="dropdown-item" href="' + AFTER + r'">[^<]*</a></li>', h)
        if m:
            h = h[:m.end()] + f'\n{m.group(1)}<li><a class="dropdown-item" href="{SLUG}">{NAME[lang]}</a></li>' + h[m.end():]; bump('menu')
    if lang == 'en' and f'nav-link" href="{SLUG}"' not in h:
        m = re.search(r'\n(\s*)<li class="nav-item"><a class="nav-link" href="' + AFTER + r'">[^<]*</a></li>', h)
        if m:
            h = h[:m.end()] + f'\n{m.group(1)}<li class="nav-item"><a class="nav-link" href="{SLUG}">{NAME[lang]}</a></li>' + h[m.end():]; bump('footer')
    base = os.path.basename(f)[:-5]
    if base in RELATED:
        m = re.search(REL_H2, h, re.S)
        if m and f'{SLUG}"' not in m.group(2):
            pre = '' if lang == 'en' else f'/{lang}/'
            h = h[:m.start(3)] + f' · <a href="{pre}{SLUG}">{SHORT[lang]}</a>' + h[m.start(3):]; bump('related')
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); bump('files')
print('inject_links_80d', counts)
