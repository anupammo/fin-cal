"""Category hubs: a "Browse by category" chip row on the English, Hindi and Bengali home pages. Safe to re-run."""
import os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, 'tools/page-generator')
from p_hubs import HUBS, ALL

HEAD = {'en': 'Browse by category', 'hi': 'श्रेणी के हिसाब से देखें', 'bn': 'বিভাগ অনুযায়ী দেখুন'}
n = 0
for lang in ALL:
    f = 'index.html' if lang == 'en' else f'{lang}/index.html'
    h = open(f, encoding='utf-8', newline='').read()
    if 'id="ng-categories"' in h:
        continue
    pre = '/' if lang == 'en' else f'/{lang}/'
    chips = ''.join(f'<a class="ng-chip" href="{pre}{s}">{t[ALL.index(lang)]}</a>' for s, t, *_ in HUBS)
    block = f'''    <section class="container my-4" id="ng-categories">
        <h2 class="h5 mb-2">{HEAD[lang]}</h2>
        <div class="d-flex flex-wrap gap-2">{chips}</div>
    </section>
'''
    if lang == 'en':  # place before the enclosing section/div of the "New & updated" block
        i = h.index('            <h2 class="h4 mb-3">New &amp; updated for FY 2026-27</h2>')
        i = h.rfind('\n    <', 0, i) + 1
    else:             # directly under the hero, as on the English page
        i = h.index('</header>') + len('</header>\n')
    h = h[:i] + block + h[i:]
    open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
print('home pages', n)
