#!/usr/bin/env python3
"""Wire the government-schemes pages (p_schemes.py) into the site, in English, Hindi and Bengali. Pipeline step, run by
build_taxseason.sh after the menu scripts; safe to re-run (a second run changes nothing). Everything is driven by the
scheme files, so a new schemes_data/**/<slug>.json needs no change here.

  - menus: "Government schemes" and "Scheme finder" at the end of the first (investment/savings schemes) dropdown,
    after the PMSBY item, on every page;
  - home pages: a "Government schemes" card after the ELSS card;
  - the scheme's own calculator (the first entry of its related_calculators) gets a "Scheme guide →" line under its
    heading, between <!-- ng-scheme-guide --> markers;
  - sitemap.xml, docs/url-map.txt, sitemap.html and src/llms.njk list the hub, the finder, every state hub
    (/<state-key>-government-schemes, one per state with a state scheme) and every scheme guide.
"""
import html, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schemes_common as C  # noqa: E402

REPO = C.REPO
SITE = C.SITE
MENU = {'en': ('Government schemes', 'Scheme finder'), 'hi': ('सरकारी योजनाएँ', 'योजना खोजक'), 'bn': ('সরকারি প্রকল্প', 'প্রকল্প খোঁজার টুল')}
CARD = {'en': ('Government schemes', 'APY, PMSBY, PMJJBY, SSY and more: who can apply and how'),
        'hi': ('सरकारी योजनाएँ', 'APY, PMSBY, PMJJBY, SSY और भी: कौन आवेदन कर सकता है, कैसे।'),
        'bn': ('সরকারি প্রকল্প', 'APY, PMSBY, PMJJBY, SSY আর আরও: কারা আবেদন করতে পারেন, কীভাবে।')}
GUIDE = {'en': 'Scheme guide: who can apply, documents and how to apply on the official site →',
         'hi': 'योजना गाइड: कौन आवेदन कर सकता है, दस्तावेज़ और आधिकारिक साइट पर आवेदन का तरीक़ा →',
         'bn': 'প্রকল্প গাইড: কারা আবেদন করতে পারেন, নথি আর সরকারি সাইটে আবেদনের উপায় →'}
GBLOCK = re.compile(r'[ \t]*<!-- ng-scheme-guide -->.*?<!-- /ng-scheme-guide -->\n', re.S)
PMSBY_ITEM = re.compile(r'\n([ \t]*)<li><a class="dropdown-item"\s+href="pradhan-mantri-suraksha-bima-yojana-pmsby-calculator">PMSBY\s+[^<]+</a></li>')


def rd(p):
    return open(os.path.join(REPO, p), encoding='utf-8').read()


def wr(p, s):
    if rd(p) != s:
        with open(os.path.join(REPO, p), 'w', encoding='utf-8', newline='') as f:
            f.write(s)
        return True
    return False


def all_pages():
    import glob
    os.chdir(REPO)
    return sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html'))


def menus_and_cards(schemes):
    changed = 0
    own = {}  # lang-relative calculator path -> scheme
    for d in schemes:
        # a general calculator (EMI, EPF...) listed first is a related tool, not the scheme's own: no guide line there
        if d.get('related_calculators') and d.get('calculator_is_own', True):
            for lang in C.LANGS:
                own[C.calc(lang, d['related_calculators'][0])] = d
    for f in all_pages():
        lang = f.split('/')[0] if '/' in f else 'en'
        s = o = rd(f)
        hub, fin = MENU[lang]
        if f'dropdown-item" href="{C.HUB}"' not in s:
            s = PMSBY_ITEM.sub(lambda m: m.group(0) + f'\n{m.group(1)}<li><hr class="dropdown-divider"></li>'
                               f'\n{m.group(1)}<li><a class="dropdown-item" href="{C.HUB}">{hub}</a></li>'
                               f'\n{m.group(1)}<li><a class="dropdown-item" href="{C.FINDER}">{fin}</a></li>', s)
        base = os.path.basename(f)[:-5]
        if base == 'index':
            t, blurb = CARD[lang]
            if lang == 'en' and f'stretched-link" href="{C.HUB}"' not in s:
                m = re.search(r'<div class="col-lg-3 col-md-4 col-6">\s*<div class="card shadow-sm h-100 p-3 border-0">\s*'
                              r'<h3 class="card-title h6 mb-1"><a class="stretched-link" href="elss-calculator">.*?</div>\s*</div>\n', s, re.S)
                assert m, 'index.html: ELSS card not found'
                s = s[:m.end()] + f'''                <div class="col-lg-3 col-md-4 col-6">
                    <div class="card shadow-sm h-100 p-3 border-0">
                        <h3 class="card-title h6 mb-1"><a class="stretched-link" href="{C.HUB}">{t}</a></h3>
                        <p class="small text-muted mb-0">{blurb}</p>
                    </div>
                </div>
''' + s[m.end():]
            if lang != 'en' and f'href="/{lang}/{C.HUB}"' not in s:
                m = re.search(r'\n(\s*)<div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="/'
                              + lang + r'/elss-calculator">\s*<div class="card-body">.*?</div></a></div>', s, re.S)
                assert m, f'{f}: ELSS card not found'
                s = s[:m.end()] + (f'\n{m.group(1)}<div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="/{lang}/{C.HUB}">'
                                   f'\n{m.group(1)}    <div class="card-body"><h3 class="h6 mb-1">{t}</h3><p class="small text-body-secondary mb-0">{blurb}</p></div></a></div>') + s[m.end():]
        if base not in own and '<!-- ng-scheme-guide -->' in s:
            s = GBLOCK.sub('', s)  # a scheme no longer claims this calculator
        if base in own:
            d = own[base]
            s = GBLOCK.sub('', s)
            m = re.search(r'</h1>\n?(?:([ \t]*)<p class="text-muted small[^"]*">.*?</p>\n)?', s, re.S)
            assert m, f'{f}: no h1'
            ind = m.group(1) or ' ' * 32
            at = m.end() if m.group(0).endswith('\n') else m.end()
            blk = (f'{ind}<!-- ng-scheme-guide -->\n{ind}<p class="small mb-3"><a href="{C.href(lang, C.page_slug(d))}">{GUIDE[lang]}</a></p>\n'
                   f'{ind}<!-- /ng-scheme-guide -->\n')
            if not m.group(0).endswith('\n'):
                blk = '\n' + blk
            s = s[:at] + blk + s[at:]
        if s != o:
            wr(f, s)
            changed += 1
    return changed


def urls(schemes):
    """(lang, slug) of every page in the section: hub, finder, state hubs, then the scheme guides."""
    slugs = [C.HUB, C.FINDER] + [C.state_hub_slug(k) for k in C.scheme_states(schemes)] + [C.page_slug(d) for d in schemes]
    return [(lang, s) for s in slugs for lang in C.LANGS]


OURS = (r'(?:(?:hi|bn)/)?(?:' + C.HUB + '|' + C.FINDER + r'|[a-z0-9-]+' + C.PAGE_SUFFIX
        + '|(?:' + '|'.join(sorted(C.STATE_KEYS)) + ')' + C.STATE_HUB_SUFFIX + ')')


def meta(lang, slug, what):
    s = rd(C.rel(lang, slug) + '.html')
    if what == 'lastmod':
        m = re.search(r'<meta property="article:modified_time" content="([^"]+)"', s)
    else:
        m = re.search(r'<h1\b[^>]*>(.*?)</h1>', s, re.S)
    assert m, (lang, slug, what)
    return re.sub(r'\s+', ' ', m.group(1)).strip()


def sitemap_xml(schemes):
    s = re.sub(r'<url>\s*<loc>https://nivesguru\.in/' + OURS + r'</loc>.*?</url>\n', '', rd('sitemap.xml'), flags=re.S)
    blk = ''.join(f'<url>\n  <loc>{SITE}{C.rel(lang, slug)}</loc>\n  <lastmod>{meta(lang, slug, "lastmod")}</lastmod>\n'
                  f'  <priority>{"0.80" if lang == "en" else "0.70"}</priority>\n</url>\n' for lang, slug in urls(schemes))
    i = s.rindex('</urlset>')
    return wr('sitemap.xml', s[:i] + blk + s[i:])


def url_map(schemes):
    lines = [x for x in rd('docs/url-map.txt').split('\n') if not re.fullmatch('/' + OURS, x)]
    while lines and lines[-1] == '':
        lines.pop()
    lines += ['/' + C.rel(lang, slug) for lang, slug in urls(schemes)]
    return wr('docs/url-map.txt', '\n'.join(lines) + '\n')


def sitemap_html(schemes):
    s = re.sub(r'\t\t\t<li class="lpage"><a href="https://nivesguru\.in/' + OURS + r'"[^\n]*</li>\n', '', rd('sitemap.html'))
    for lang in C.LANGS:
        anchor = SITE + C.rel(lang, 'apy-calculator')
        m = re.search(r'<li class="lpage"><a href="' + re.escape(anchor) + r'"[^>]*>.*?</li>\n', s, re.S)
        assert m, 'sitemap.html: APY entry not found for ' + lang
        items = ''.join(f'\t\t\t<li class="lpage"><a href="{SITE}{C.rel(lang, slug)}">{meta(lang, slug, "h1")}</a></li>\n'
                        for lg, slug in urls(schemes) if lg == lang)
        s = s[:m.end()] + items + s[m.end():]
    return wr('sitemap.html', s)


def llms(schemes):
    s = re.sub(r'## Government schemes\n.*?(?=\n## )', '', rd('src/llms.njk'), flags=re.S)
    s = re.sub(r'\n{3,}(## Coverage)', r'\n\n\1', s)
    lines = ['## Government schemes', '',
             '- [Government schemes](https://nivesguru.in/government-schemes): Government of India schemes, what each gives, '
             'who can apply and how to apply on the official site; search and filters (also in Hindi and Bengali)',
             '- [Scheme finder](https://nivesguru.in/scheme-finder): optional questions (age, state, work, income) that list schemes to '
             'look at with the reason and the official link; runs in the browser, nothing stored or sent']
    for k in C.scheme_states(schemes):
        n = C.state_name(k, 'en')
        lines.append(f'- [{n} government schemes]({SITE}{C.state_hub_slug(k)}): schemes of the Government of {n}, '
                     f'plus the central schemes that also apply there (also in Hindi and Bengali)')
    for d in schemes:
        summ = d['summary'].split(': ', 1)[-1].rstrip('.')
        lines.append(f'- [{html.unescape(d["name_en"])}]({SITE}{C.page_slug(d)}): {summ} (last checked {d["last_checked"]})')
    m = re.search(r'\n## Coverage', s)
    assert m, 'src/llms.njk: "## Coverage" heading not found'
    return wr('src/llms.njk', s[:m.start()] + '\n' + '\n'.join(lines) + '\n' + s[m.start():])


def main():
    schemes = C.load_all()
    missing = [C.rel(lang, s) for lang, s in urls(schemes) if not os.path.exists(os.path.join(REPO, C.rel(lang, s) + '.html'))]
    if missing:
        sys.exit('schemes_wire: run p_schemes.py first; missing ' + ', '.join(missing))
    n = menus_and_cards(schemes)
    files = [f for f, fn in (('sitemap.xml', sitemap_xml), ('docs/url-map.txt', url_map), ('sitemap.html', sitemap_html),
                             ('src/llms.njk', llms)) if fn(schemes)]
    print(f'schemes_wire: {n} page(s) changed' + (', ' + ', '.join(files) if files else ''))


if __name__ == '__main__':
    main()
