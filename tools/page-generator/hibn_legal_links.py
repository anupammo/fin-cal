"""Links for the Hindi/Bengali privacy policy, terms and Post Office RD pages (p_legal_hibn.py, p_pord_hibn.py). Safe to re-run.

- hi/ and bn/ footers: "प्राइवेसी पॉलिसी", "नियम और शर्तें", "গোপনীয়তা নীতি", "শর্তাবলি" pointed at the English pages (href="../privacy-policy");
  they now open the same-language page.
- English privacy-policy, terms-and-conditions and post-office-rd-calculator: en/hi/bn/x-default hreflang links.
- hi/ and bn/ rd-calculator: a chip to the same-language Post Office RD calculator.
Runs late in build_taxseason.sh, after every step that rebuilds a footer from the old page templates.
"""
import glob, os, re
from base import REPO

SITE = 'https://nivesguru.in/'
SLUGS = ['privacy-policy', 'terms-and-conditions', 'post-office-rd-calculator']
PORD = {'hi': 'पोस्ट ऑफिस RD कैलकुलेटर', 'bn': 'পোস্ট অফিস RD ক্যালকুলেটর'}
n = {}


def bump(k):
    n[k] = n.get(k, 0) + 1


def exists(lang, slug):
    return os.path.exists(os.path.join(REPO, lang, slug + '.html'))


for lang in ('hi', 'bn'):
    for f in sorted(glob.glob(os.path.join(REPO, lang, '*.html'))):
        h = open(f, encoding='utf-8', newline='').read(); o = h
        for slug in ('privacy-policy', 'terms-and-conditions'):
            if exists(lang, slug):
                h = h.replace(f'href="../{slug}"', f'href="{slug}"')
        if os.path.basename(f) == 'rd-calculator.html' and exists(lang, 'post-office-rd-calculator') and f'href="/{lang}/post-office-rd-calculator"' not in h:
            m = re.search(r'(<h2>(?:ये कैलकुलेटर भी काम आएँगे|এই ক্যালকুলেটরগুলোও কাজে লাগবে)</h2>\s*<div class="d-flex flex-wrap gap-2">)', h)
            if m:
                h = h[:m.end()] + f'<a class="ng-chip" href="/{lang}/post-office-rd-calculator">{PORD[lang]}</a>' + h[m.end():]; bump('rd chip')
        if h != o:
            open(f, 'w', encoding='utf-8', newline='').write(h); bump(f'{lang} files')

for slug in SLUGS:
    f = os.path.join(REPO, slug + '.html')
    h = open(f, encoding='utf-8', newline='').read()
    if 'hreflang="hi"' in h or not all(exists(l, slug) for l in ('hi', 'bn')):
        continue
    alts = ''.join(f'\n    <link rel="alternate" href="{SITE}{"" if l == "en" else l + "/"}{slug}" hreflang="{l}" />' for l in ('en', 'hi', 'bn'))
    alts += f'\n    <link rel="alternate" href="{SITE}{slug}" hreflang="x-default" />'
    h, k = re.subn(r'(<link rel="canonical" href="[^"]*">)', lambda m: m.group(1) + alts, h, count=1)
    assert k == 1, f
    open(f, 'w', encoding='utf-8', newline='').write(h); bump('en hreflang')
print('hibn_legal_links:', n)
