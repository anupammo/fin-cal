"""Add the 80C planner to the Finance menu and the related-links block on English pages. Safe to re-run."""
import glob, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NEW = [('80c-tax-saving-calculator', '80C Tax-Saving Planner')]
anchor = '<li><a class="dropdown-item" href="post-office-rd-calculator">Post Office RD Calculator</a></li>'
pa = '<li class="nav-item"><a class="nav-link" href="post-office-rd-calculator">Post Office RD Calculator</a></li>'
n = 0
for f in glob.glob('*.html'):
    h = open(f, encoding='utf-8', newline='').read(); o = h
    if anchor in h and 'dropdown-item" href="80c-tax-saving-calculator"' not in h:
        h = h.replace(anchor, anchor + ''.join(f'\n                                    <li><a class="dropdown-item" href="{s}">{t}</a></li>' for s, t in NEW), 1)
    if pa in h and 'nav-link" href="80c-tax-saving-calculator"' not in h:
        h = h.replace(pa, pa + ''.join(f'\n                                <li class="nav-item"><a class="nav-link" href="{s}">{t}</a></li>' for s, t in NEW), 1)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
print('inject3 updated', n)
