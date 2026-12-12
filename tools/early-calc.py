#!/usr/bin/env python3
"""Run calculator scripts right after the calculator instead of at the end of <body>.

Pages built by tools/page-generator fill their result tables from an inline script that used to sit
after the article, FAQs and footer. On repeat visits the browser paints the empty result card first and
the tables then grow by hundreds of pixels (CLS ~0.1). Moving calc-core.js and the inline calculator
script to just after </header> means the results exist before the first paint.

Usage: python3 tools/early-calc.py [files...]   (default: every *.html, hi/*.html, bn/*.html)
Idempotent: pages already done are left alone.
"""
import glob, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))   # repo root

def fix(path):
    h = open(path, encoding='utf-8').read()
    if 'NG.bind(' not in h:
        return False
    if '<!-- ng-early-calc -->' in h:
        return add_expect(path, h)
    m = re.search(r'(    <script src="/?calc-core\.js"></script>\n(?:    <script src="[^"]+"></script>\n)*)(    <script>\n(?:(?!</script>).)*?NG\.bind\((?:(?!</script>).)*?</script>\n)', h, re.S)
    if not m or '</header>' not in h:
        return False
    block = m.group(1) + m.group(2)
    h = h[:m.start()] + h[m.end():]
    i = h.index('</header>') + len('</header>')
    h = h[:i] + '\n    <!-- ng-early-calc -->\n' + block.rstrip('\n') + h[i:]
    open(path, 'w', encoding='utf-8').write(h)
    add_expect(path, h)
    return True

EXPECT = '    <link rel="expect" href="#ng-calc-ready" blocking="render">\n'
READY = '\n    <span id="ng-calc-ready" hidden></span>'

def add_expect(path, h):
    """Chrome holds the first paint until the calculator has run (and no longer), so results never jump."""
    if 'id="ng-calc-ready"' in h:
        return False
    i = h.index('<!-- ng-early-calc -->')
    j = h.index('</script>', h.index('NG.bind(', i)) + len('</script>')
    h = h[:j] + READY + h[j:]
    h = h.replace('</head>', EXPECT + '</head>', 1)
    open(path, 'w', encoding='utf-8').write(h)
    return True

files = sys.argv[1:] or sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html'))
done = [f for f in files if fix(f)]
print(f'early-calc: moved scripts on {len(done)} page(s)')
for f in done: print('  ' + f)
