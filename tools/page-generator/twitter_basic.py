#!/usr/bin/env python3
"""Minimal share tags for pages og_images.py skips (404, offline, redirect stubs).

Redirect stubs reuse their target page's share image so a shared old link still
previews well. Idempotent; runs after og_images.py."""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def img(slug):
    s = open(os.path.join(ROOT, slug + '.html'), encoding='utf-8').read()
    m = re.search(r'<meta property="og:image" content="([^"]+)"', s)
    return m.group(1) if m else 'https://nivesguru.in/res/og/en/index.jpg'

PAGES = {
    '404': ('Page not found | Nivesguru', 'This page has moved or no longer exists. Find free money calculators for India on Nivesguru.', 'index'),
    'offline': ("You're offline | Nivesguru", 'Nivesguru needs a connection for this page. Pages you opened before still work offline.', 'index'),
    'fd-calculator': ('FD Calculator | Nivesguru', 'This page has moved to the Nivesguru FD calculator.', 'fixed-deposit-fd-calculator'),
    'sukanya-samriddhi-': ('Sukanya Samriddhi Yojana Calculator | Nivesguru', 'This page has moved to the Nivesguru Sukanya Samriddhi Yojana calculator.', 'sukanya-samriddhi-yojana-ssy-calculator'),
}

def esc(t): return t.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')

n = 0
for slug, (title, desc, src) in PAGES.items():
    p = os.path.join(ROOT, slug + '.html'); s = open(p, encoding='utf-8').read(); o = s
    s = re.sub(r'\n?\s*<!-- twitter_basic -->.*?<!-- /twitter_basic -->', '', s, flags=re.S)
    tags = [('card', 'summary_large_image'), ('site', '@Nivesguru'), ('title', title), ('description', desc), ('image', img(src)), ('image:alt', title)]
    block = '    <!-- twitter_basic -->\n' + ''.join(f'    <meta name="twitter:{k}" content="{esc(v)}">\n' for k, v in tags) + '    <!-- /twitter_basic -->\n'
    s = s.replace('</head>', block + '</head>', 1)
    if s != o: open(p, 'w', encoding='utf-8').write(s); n += 1
print(f'twitter_basic: {len(PAGES)} pages, {n} updated')
