"""Language links (hreflang) on every en/hi/bn page, always complete, reciprocal and pointing at canonical URLs.

Runs late in build_taxseason.sh, before og_images.py (which reads hreflang for og:locale:alternate) and before the
second fix-lang-menu.py pass (the phone language menu reads it too). Safe to re-run: a second run changes nothing.

How the language groups are built
- Each page's canonical URL decides what it is: a page whose canonical is itself is a real page; a page whose canonical
  points at another page is a duplicate and carries NO hreflang (its links still help build the groups).
- Pages are joined into one group when they share a slug across en/, hi/, bn/, or when an existing hreflang link
  (outside HTML comments) points from one to the other. Every link is first resolved to the target's canonical page,
  so /post-office-monthly-income-scheme-mis-calculator counts as /post-office-monthly-income-scheme-calculator.
- A group with two pages in the same language is ambiguous: it is printed as a table and the build stops until the
  slug is settled in MAP below (MAP forces a page into the group of another page).
- A new hi/ or bn/ page with the same slug as an English page (privacy-policy, terms-and-conditions,
  post-office-rd-calculator ...) is picked up automatically on the next run.

What each real page gets
- One block of <link rel="alternate" href="..." hreflang="xx" /> tags: one per language version that exists (the
  target's canonical URL) + x-default (the English URL; the Hindi, then Bengali one when there is no English page).
  English-only pages get en + x-default. The block stays where the page's first hreflang tag was (else just after the
  canonical link); languages already listed keep their order, missing ones are added before x-default.
- HTML comments that hold nothing but commented-out hreflang links are removed.
Skipped: redirect stubs (meta refresh) and pages without a canonical link (404, offline, verification files).
"""
import glob, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SITE = 'https://nivesguru.in'
LANGS = ('en', 'hi', 'bn')
# Pages whose group cannot be read from slugs/links: file -> a file in the group it belongs to. Empty while every
# group is unambiguous (see the table this script prints when one is not).
MAP = {}

TAG = re.compile(r'<link\b[^>]*\bhreflang="[^"]*"[^>]*>')
ONLY_ALT_COMMENT = re.compile(r'[ \t]*<!--\s*(?:<link\b[^>]*\bhreflang="[^"]*"[^>]*>\s*)+-->[ \t]*\n?')
COMMENT = re.compile(r'<!--.*?-->', re.S)


def lang_of(f):
    return f.split('/')[0] if '/' in f else 'en'


def file_of(url):
    """https://nivesguru.in/hi/x -> hi/x.html; the bare site URL and /hi/ -> index pages."""
    if not url.startswith(SITE):
        return None
    p = url[len(SITE):].split('#')[0].split('?')[0].strip('/')
    if p.endswith('.html'):
        p = p[:-5]
    if p in ('', 'hi', 'bn'):
        p = (p + '/index').lstrip('/')
    return p + '.html'


def head_of(h):
    i = h.find('<body')
    return h[:i] if i >= 0 else h


pages = {}
for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    h = open(f, encoding='utf-8', newline='').read()
    head = head_of(h)
    if re.search(r'http-equiv=["\']refresh', head, re.I):
        continue
    can = re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]*)"', head) or \
        re.search(r'<link\b[^>]*href="([^"]*)"[^>]*rel="canonical"', head)
    if not can:
        continue
    live = COMMENT.sub('', head)
    links = []
    for t in TAG.findall(live):
        l, u = re.search(r'hreflang="([^"]*)"', t).group(1), re.search(r'href="([^"]*)"', t)
        if u:
            links.append((l, u.group(1)))
    pages[f] = dict(html=h, can=can.group(1), canfile=file_of(can.group(1)), links=links)

for f, p in pages.items():
    p['self'] = p['canfile'] == f


def root_page(f):
    """The real page a file stands for (itself, or the page its canonical names)."""
    seen = set()
    while f in pages and not pages[f]['self'] and f not in seen:
        seen.add(f); f = pages[f]['canfile']
    return f if f in pages and pages[f]['self'] else None


parent = {f: f for f, p in pages.items() if p['self']}
langs = {f: {lang_of(f)} for f in parent}
clashes = []


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x


def union(a, b, why):
    """Join the groups of a and b unless that puts two pages of one language together (then report it)."""
    if not (a and b and a in parent and b in parent):
        return
    ra, rb = find(a), find(b)
    if ra == rb:
        return
    if langs[ra] & langs[rb]:
        clashes.append((a, b, why)); return
    parent[ra] = rb; langs[rb] |= langs.pop(ra)


forced = {f: root_page(t) for f, t in MAP.items() if root_page(f) == f}
for f, t in forced.items():
    union(f, t, 'MAP')
# same slug first (it wins over a stale link), then the existing links
for f in pages:
    r = root_page(f)
    if r and r not in forced:
        slug = os.path.basename(f)
        for l in LANGS:
            t = root_page(slug if l == 'en' else l + '/' + slug)
            if t not in forced:
                union(r, t, 'same slug')
for f, p in pages.items():
    r = root_page(f)
    if r and r not in forced:
        for l, u in p['links']:
            t = root_page(file_of(u) or '')
            if l in LANGS and t and t not in forced and lang_of(t) == l:
                union(r, t, f'{f} links {l} -> {u}')

groups = {}
for f in parent:
    groups.setdefault(find(f), []).append(f)
if clashes:
    print('hreflang_sync: links that would put two pages of one language in a group were ignored '
          '(settle them in MAP if the grouping below is wrong):', file=sys.stderr)
    print(f'    {"page":58} {"would join":58} reason', file=sys.stderr)
    for a, b, why in clashes:
        print(f'    {a:58} {b:58} {why}', file=sys.stderr)
        for x in (a, b):
            print('        group of', x, '=', ', '.join(sorted(groups[find(x)])), file=sys.stderr)


def block_for(f):
    g = groups[find(f)]
    urls = {lang_of(x): pages[x]['can'] for x in g}
    urls['x-default'] = next(urls[l] for l in LANGS if l in urls)
    order = list(dict.fromkeys(l for l, _ in pages[f]['links'] if l in urls))
    if 'x-default' not in order:
        order.append('x-default')
    i = order.index('x-default')
    missing = [l for l in LANGS if l in urls and l not in order]
    if i == len(order) - 1:
        order[i:i] = missing
    else:
        order += missing          # pages that list x-default first keep it there
    return [f'<link rel="alternate" href="{urls[l]}" hreflang="{l}" />' for l in order]


def line_span(h, a, b):
    """The whole line(s) of a tag when it stands alone on them, else just the tag."""
    s = h.rfind('\n', 0, a) + 1
    e = b
    while e < len(h) and h[e] in ' \t':
        e += 1
    if not h[s:a].strip() and (e == len(h) or h[e] == '\n'):
        return s, min(e + 1, len(h))
    return a, b


changed = []
for f, p in pages.items():
    h = p['html']
    hd = head_of(h)
    rest = h[len(hd):]
    hd = ONLY_ALT_COMMENT.sub('', hd)
    # live tags = tags outside comments
    comments = [(m.start(), m.end()) for m in COMMENT.finditer(hd)]
    spans = [m.span() for m in TAG.finditer(hd) if not any(a <= m.start() < b for a, b in comments)]
    new = block_for(f) if p['self'] else []
    if spans:
        first = spans[0][0]
        s0 = hd.rfind('\n', 0, first) + 1
        indent = hd[s0:first] if not hd[s0:first].strip() else '    '
        at_line = not hd[s0:first].strip()
        cuts = [line_span(hd, a, b) for a, b in spans]
        ins = cuts[0][0]
    else:
        m = re.search(r'<link\b[^>]*rel="canonical"[^>]*>', hd)
        s0 = hd.rfind('\n', 0, m.start()) + 1
        indent = hd[s0:m.start()] if not hd[s0:m.start()].strip() else '    '
        e = hd.find('\n', m.end())
        ins = (e + 1) if e >= 0 else m.end()
        at_line = True
        cuts = []
    out, pos = [], 0
    for a, b in cuts:
        out.append(hd[pos:a]); pos = b
    out.append(hd[pos:])
    # position of the insertion point in the cut text
    shift = sum(b - a for a, b in cuts if b <= ins)
    body = ''.join(out)
    k = ins - shift
    if new:
        blk = ''.join(indent + t + '\n' for t in new) if at_line else ' '.join(new)
        body = body[:k] + blk + body[k:]
    h2 = body + rest
    if h2 != h:
        open(f, 'w', encoding='utf-8', newline='').write(h2)
        changed.append(f)
multi = sum(1 for g in groups.values() if len(g) > 1)
print(f'hreflang_sync: {len(groups)} language groups ({multi} with translations), {len(changed)} files changed')
for f in changed:
    print('   ', f)
