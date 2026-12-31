"""Wire the Hindi and Bengali XIRR calculators (p_xirr_lang.py) into the site. Safe to re-run.

- English xirr-calculator.html: hreflang links to the hi/bn pages (p_xirr.py carries the same alternates for rebuilds).
- Every hi/ and bn/ page: the XIRR calculator in the menu, right after the CAGR calculator.
The hi/bn SIP hub cards come from p_hubs.py, which lists every hub page that exists.
"""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SITE = 'https://nivesguru.in/'
n = 0

f = 'xirr-calculator.html'
h = open(f, encoding='utf-8', newline='').read()
if 'hreflang="hi"' not in h:
    canon = '    <link rel="canonical" href="https://nivesguru.in/xirr-calculator">\n'
    assert canon in h
    alts = ''.join(f'    <link rel="alternate" href="{SITE}{p}xirr-calculator" hreflang="{l}" />\n'
                   for l, p in (('en', ''), ('hi', 'hi/'), ('bn', 'bn/'), ('x-default', '')))
    h = h.replace(canon, canon + alts, 1)
    open(f, 'w', encoding='utf-8', newline='').write(h); n += 1

NAME = {'hi': 'XIRR कैलकुलेटर', 'bn': 'XIRR ক্যালকুলেটর'}
DROP = re.compile(r'(\n(\s*)<li><a class="dropdown-item" href="cagr-calculator">[^<]*</a></li>)')
for lang in NAME:
    for f in sorted(glob.glob(f'{lang}/*.html')):
        h = open(f, encoding='utf-8', newline='').read()
        if 'dropdown-item" href="xirr-calculator"' in h:
            continue
        h2 = DROP.sub(lambda m: m.group(1) + '\n' + m.group(2) + f'<li><a class="dropdown-item" href="xirr-calculator">{NAME[lang]}</a></li>', h, 1)
        if h2 != h:
            open(f, 'w', encoding='utf-8', newline='').write(h2); n += 1
print('xirr hi/bn wired on', n, 'pages')
