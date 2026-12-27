"""Retire the 99 per-bank FD/RD/savings pages in favour of the three bank calculators built by p_bankhub.py.

Run last in the pipeline (build_taxseason.sh). Safe to re-run.
- Old pages stay online (bookmarks keep working) but get `noindex, follow` and a notice linking to the new page.
- Menus, chips and list items that pointed at old pages collapse into one item for the new page.
- Every other link to an old page now points to the new page with the bank preselected (#hdfc).
- sitemap.xml, sitemap.html, theme.js search and llms.txt drop the old pages and list the new ones.
"""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

BANKS = ['sbi', 'hdfc', 'icici', 'axis', 'kotak', 'pnb', 'bob', 'boi', 'canara', 'ubi', 'idbi']
HUB = {'fd': 'bank-fd-calculator', 'rd': 'bank-rd-calculator', 'sb': 'bank-savings-interest-calculator'}
NAME = {'fd': ('Bank FD Calculator', 'बैंक FD कैलकुलेटर', 'ব্যাংক FD ক্যালকুলেটর'),
        'rd': ('Bank RD Calculator', 'बैंक RD कैलकुलेटर', 'ব্যাংক RD ক্যালকুলেটর'),
        'sb': ('Savings Account Interest Calculator', 'बचत खाता ब्याज कैलकुलेटर', 'সেভিংস অ্যাকাউন্ট সুদ ক্যালকুলেটর')}
LI = {'en': 0, 'hi': 1, 'bn': 2}
OLD = re.compile(r'^(' + '|'.join(BANKS) + r')-(fd|rd|sb)-calculator$')
NOTE = ('This page is no longer updated. All 11 banks are now in one calculator:',
        'यह पेज अब अपडेट नहीं होता। सभी 11 बैंक अब एक ही कैलकुलेटर में हैं:',
        'এই পেজ আর আপডেট হয় না। সব 11টা ব্যাংক এখন একটাই ক্যালকুলেটরে:')
# Pages that Search Console showed were indexed and earning impressions (16-month export, 26 Dec 2026):
# the older English SBI/PNB/BoB/BoI/Union pages and four Hindi ones. They stay indexed and keep their own links;
# they get a "compare with other banks" note instead of the retirement notice.
from retire_banks_keep import KEEP  # noqa: E402
CMP = ('Compare this bank with 10 others in one calculator:', 'इस बैंक की तुलना 10 दूसरे बैंकों से एक ही कैलकुलेटर में करें:',
       'এই ব্যাংকের সঙ্গে আরও 10টা ব্যাংকের তুলনা একটাই ক্যালকুলেটরে করুন:')
stats = {}


def bump(k):
    stats[k] = stats.get(k, 0) + 1


def target(url, page_lang):
    """(lang, bank, product) if url points at an old bank page, else None."""
    u = re.sub(r'^https?://(www\.)?nivesguru\.in', '', url).split('#')[0].split('?')[0]
    if u.endswith('.html'):
        u = u[:-5]
    if u.startswith('/'):
        parts = u.strip('/').split('/')
        lang, slug = (parts[0], parts[1]) if len(parts) == 2 and parts[0] in ('hi', 'bn') else ('en', parts[0] if parts else '')
    else:
        lang, slug = page_lang, u
    m = OLD.match(slug)
    return (lang, m.group(1), m.group(2)) if m and (lang, m.group(1), m.group(2)) not in KEEP else None


def kept_href(lang, b, prod):
    return '/' + (f'{b}-{prod}-calculator' if lang == 'en' else f'{lang}/{b}-{prod}-calculator')


def hub_href(lang, prod):
    return '/' + (HUB[prod] if lang == 'en' else f'{lang}/{HUB[prod]}')


def process(f, lang):
    h = open(f, encoding='utf-8', newline='').read(); o = h
    def norm(u):
        u = re.sub(r'^https?://(www\.)?nivesguru\.in', '', u).split('#')[0]
        return u if u.startswith('/') else ('/' if lang == 'en' else f'/{lang}/') + u
    LIRE = r'(?P<lead>\n[ \t]*)?(?P<pre><li[^>]*>\s*<a (?:[^>]*\s)?href=")(?P<u>[^"]+)(?P<mid>"[^>]*>)[^<]*(?P<post></a>\s*</li>)'
    CHRE = r'(?P<lead>)(?P<pre><a class="ng-chip" href=")(?P<u>[^"]+)(?P<mid>">)[^<]*(?P<post></a>)'

    # 1. menu items, list items and chips: first one becomes the new page, the rest go
    for rx in (LIRE, CHRE):
        have = {norm(m.group('u')) for m in re.finditer(rx, h)}
        def item(m):
            t = target(m.group('u'), lang)
            if not t:
                return m.group(0)
            hh = hub_href(t[0], t[2])
            if hh in have:
                bump('removed'); return ''
            have.add(hh); bump('collapsed')
            return (m.group('lead') or '') + m.group('pre') + hh + m.group('mid') + NAME[t[2]][LI[t[0]]] + m.group('post')
        h = re.sub(rx, item, h)
    # cards on hub pages: drop whole card blocks for old pages
    h = re.sub(r'\n\s*<div class="col-12 col-md-6 col-lg-4"><a class="card[^"]*" href="([^"]+)">.*?</a></div>',
               lambda m: '' if target(m.group(1), lang) else m.group(0), h, flags=re.S)
    # 2. every remaining link: point at the new page with the bank preselected
    def link(m):
        t = target(m.group(2), lang)
        if not t:
            return m.group(0)
        bump('relinked'); return m.group(1) + hub_href(t[0], t[2]) + '#' + t[1] + '"'
    h = re.sub(r'(<a\b[^>]*\shref=")([^"]+)"', link, h)
    def back(m):
        lg = m.group(2) or 'en'; prod = {'fd': 'fd', 'rd': 'rd', 'savings-interest': 'sb'}[m.group(3)]
        if (lg, m.group(4), prod) in KEEP and 'ng-compare' not in m.group(1):
            bump('restored'); return m.group(1) + kept_href(lg, m.group(4), prod) + '"'
        return m.group(0)
    h = re.sub(r'(<a\b[^>]*\shref=")/(?:(hi|bn)/)?bank-(fd|rd|savings-interest)-calculator#([a-z]+)"', back, h)
    # JSON-LD ItemList urls on hub pages
    h = re.sub(r'\{\s*"@type": "ListItem",[^{}]*"url": "https://nivesguru\.in/([^"]+)"[^{}]*\},?', lambda m: '' if target('/' + m.group(1), 'en') else m.group(0), h)
    h = re.sub(r',(\s*\])', r'\1', h) if h != o and '"ItemList"' in h else h

    # 3. the old page itself
    base = os.path.basename(f)[:-5]
    m = OLD.match(base)
    if m and (lang, m.group(1), m.group(2)) in KEEP:
        prod, b = m.group(2), m.group(1)
        h = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="index, follow, max-image-preview:large">', h, count=1)
        cmp_ = (f'<p class="ng-compare alert alert-light small mb-3" role="note">{CMP[LI[lang]]} '
                f'<a class="ng-compare" href="{hub_href(lang, prod)}#{b}"><b>{NAME[prod][LI[lang]]} →</b></a></p>')
        if 'ng-retired' in h:
            h = re.sub(r'<p class="ng-retired[^"]*"[^>]*>.*?</p>', cmp_, h, count=1, flags=re.S)
        elif 'class="ng-compare alert' not in h:  # the page's own body may carry ng-compare links
            h = re.sub(r'(<h1\b[^>]*>.*?</h1>)', lambda x: x.group(1) + '\n                        ' + cmp_, h, count=1, flags=re.S)
        bump('kept')
    elif m:
        prod, b = m.group(2), m.group(1)
        h = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, follow">', h, 1)
        if 'name="robots"' not in h:
            h = h.replace('</title>', '</title>\n    <meta name="robots" content="noindex, follow">', 1)
        if 'ng-retired' not in h:
            note = (f'\n                        <p class="ng-retired alert alert-info small mb-3" role="note">{NOTE[LI[lang]]} '
                    f'<a href="{hub_href(lang, prod)}#{b}"><b>{NAME[prod][LI[lang]]} →</b></a></p>')
            h = re.sub(r'(<h1\b[^>]*>.*?</h1>)', lambda x: x.group(1) + note, h, count=1, flags=re.S)
        bump('retired')
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); bump('files')


for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    process(f, f.split('/')[0] if '/' in f else 'en')

# sitemap.xml: drop old pages, add the new ones
s = open('sitemap.xml', encoding='utf-8').read(); o = s
s = re.sub(r'<url>\s*<loc>https://nivesguru\.in/((?:hi|bn)/)?(' + '|'.join(BANKS) + r')-(fd|rd|sb)-calculator</loc>.*?</url>\s*',
           lambda m: m.group(0) if ((m.group(1) or 'en/')[:-1], m.group(2), m.group(3)) in KEEP else '', s, flags=re.S)
for lang, b, prod in sorted(KEEP):
    loc = 'https://nivesguru.in' + kept_href(lang, b, prod)
    if f'<loc>{loc}</loc>' not in s:
        s = s.replace('</urlset>', f'<url>\n  <loc>{loc}</loc>\n  <lastmod>2026-12-26T20:00:00+05:30</lastmod>\n  <priority>{"0.70" if lang == "en" else "0.60"}</priority>\n</url>\n</urlset>')
for lang in ('en', 'hi', 'bn'):
    for prod in HUB:
        loc = 'https://nivesguru.in' + hub_href(lang, prod)
        if f'<loc>{loc}</loc>' not in s:
            s = s.replace('</urlset>', f'<url>\n  <loc>{loc}</loc>\n  <lastmod>2026-12-26T20:00:00+05:30</lastmod>\n  <priority>{"0.80" if lang == "en" else "0.70"}</priority>\n</url>\n</urlset>')
if s != o:
    open('sitemap.xml', 'w', encoding='utf-8').write(s); bump('sitemap')

# theme.js search: replace per-bank entries with the three calculators
t = open('assets/js/theme.js', encoding='utf-8').read(); o = t
t = re.sub(r"\n\s*\['[^'\n]*', '(?:" + '|'.join(BANKS) + r")-(?:fd|rd|sb)-calculator', 'Bank', '[^'\n]*'\],", '', t)
if "'bank-fd-calculator'" not in t:
    names = 'sbi hdfc icici axis kotak pnb punjab national bank of baroda bob bank of india boi canara union ubi idbi'
    add = (f"\n        ['Bank FD Calculator (SBI, HDFC, ICICI, Axis & more)', 'bank-fd-calculator', 'Bank', 'fd fixed deposit bank {names}'],"
           f"\n        ['Bank RD Calculator (SBI, HDFC, ICICI, Axis & more)', 'bank-rd-calculator', 'Bank', 'rd recurring deposit bank {names}'],"
           f"\n        ['Savings Account Interest Calculator (11 banks)', 'bank-savings-interest-calculator', 'Bank', 'savings account sb interest bank {names}'],")
    t = t.replace('var CALCS = [', 'var CALCS = [' + add, 1)
if t != o:
    open('assets/js/theme.js', 'w', encoding='utf-8').write(t); bump('search')

# llms.txt (and its template): drop old bank lines
for f in ['llms.txt', 'src/llms.njk']:
    if os.path.exists(f):
        x = open(f, encoding='utf-8').read(); o = x
        x = re.sub(r'\n[^\n]*nivesguru\.in/(?:(?:hi|bn)/)?(?:' + '|'.join(BANKS) + r')-(?:fd|rd|sb)-calculator\b[^\n]*', '', x)
        if 'bank-fd-calculator' not in x and '](https://nivesguru.in/fixed-deposit-fd-calculator)' in x:
            x = re.sub(r'(\n[^\n]*\]\(https://nivesguru\.in/fixed-deposit-fd-calculator\)[^\n]*)',
                       r'\1\n- [Bank FD Calculator](https://nivesguru.in/bank-fd-calculator): FD maturity for SBI, HDFC, ICICI, Axis, Kotak, PNB, BoB, BoI, Canara, Union and IDBI Bank'
                       r'\n- [Bank RD Calculator](https://nivesguru.in/bank-rd-calculator): RD maturity for the same 11 banks'
                       r'\n- [Savings Account Interest Calculator](https://nivesguru.in/bank-savings-interest-calculator): savings interest for the same 11 banks', x, count=1)
        if x != o:
            open(f, 'w', encoding='utf-8').write(x); bump('llms')
# Redirect stubs for old addresses that Google still requests (Search Console "Not found (404)").
# Written last because the theme scripts in the pipeline rewrite every page. Also passthrough in eleventy.config.js.
REDIRECTS = {'fd-calculator': ('fixed-deposit-fd-calculator', 'FD Calculator'),
             'sukanya-samriddhi-': ('sukanya-samriddhi-yojana-ssy-calculator', 'Sukanya Samriddhi Calculator')}
for old, (new, name) in REDIRECTS.items():
    open(old + '.html', 'w', encoding='utf-8').write(f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Moved: {name} | Nivesguru</title>
    <meta name="robots" content="noindex, follow">
    <link rel="canonical" href="https://nivesguru.in/{new}">
    <meta http-equiv="refresh" content="0; url=/{new}">
    <script>location.replace('/{new}' + location.hash);</script>
</head>
<body>
    <p>This page has moved to the <a href="/{new}">{name}</a>.</p>
</body>
</html>
""")
print(stats)
