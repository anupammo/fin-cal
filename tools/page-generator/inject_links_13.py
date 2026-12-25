"""Add the festival wishes hub to the home pages' "Browse by category" row. Safe to re-run."""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
LAB = {'en': ('/wishes', 'Festival Wishes & Cards'), 'hi': ('/hi/wishes', 'त्योहारों की शुभकामनाएं'), 'bn': ('/bn/wishes', 'উৎসবের শুভেচ্ছা')}
n = 0
for lang, f in [('en', 'index.html'), ('hi', 'hi/index.html'), ('bn', 'bn/index.html')]:
    h = open(f, encoding='utf-8', newline='').read()
    href, lab = LAB[lang]
    i = h.find('id="ng-categories"')
    if i < 0 or f'href="{href}"' in h[i:i + 4000]:
        continue
    j = h.index('</div>', i)
    h = h[:j] + f'<a class="ng-chip" href="{href}">{lab}</a>' + h[j:]
    open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
print('home chips', n)
