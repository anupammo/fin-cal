#!/usr/bin/env python3
"""Wire the published "Budget 2027: what changed" article (en/hi/bn) into the site. Pipeline step.

Runs in build_taxseason.sh on every build. Until budget-2027.html, hi/budget-2027.html and
bn/budget-2027.html exist at the repo root (they are written by budget_day.sh on Budget day), it
does nothing at all. Once they exist it keeps these in place (idempotent; a re-run changes nothing):

  - a short "What Budget 2027 changed" card, between <!-- ng-budget2027 --> markers, on
    tax-calculators.html and income-tax-calculator.html in English, Hindi and Bengali;
  - the three URLs in sitemap.xml (after each language's income tax calculator; lastmod is the
    article's own article:modified_time), docs/url-map.txt, sitemap.html and src/llms.njk.

It never touches the calculators or their rules (that is the 1 April switch: tax_rules.CURRENT +
tax_apply.py, see budget_2027_draft.py README step 5). To take the cards down later, set
SHOW_CARDS = False and rebuild.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import tax_rules  # noqa: E402

SLUG = 'budget-2027'
LANGS = ('en', 'hi', 'bn')
SITE = 'https://nivesguru.in/'
SHOW_CARDS = True

CARD = {  # heading, text, extra sentence on the calculator page ({fy} = the rules the calculator uses)
    'en': ('What Budget 2027 changed',
           'Slabs, 87A rebate, standard deduction and deduction limits, with tax on ₹8–30 lakh salaries before and after the Budget.',
           ' This calculator uses the FY {fy} rules.'),
    'hi': ('बजट 2027 में क्या बदला',
           'स्लैब, 87A रिबेट, स्टैंडर्ड डिडक्शन और कटौतियों की सीमा, साथ में ₹8–30 लाख की सैलरी पर बजट से पहले और बाद का टैक्स।',
           ' यह कैलकुलेटर FY {fy} के नियमों से हिसाब लगाता है।'),
    'bn': ('বাজেট 2027-এ কী বদলাল',
           'স্ল্যাব, 87A রিবেট, স্ট্যান্ডার্ড ডিডাকশন আর ছাড়ের সীমা, সঙ্গে ₹8–30 লাখ মাইনেতে বাজেটের আগের ও পরের কর।',
           ' এই ক্যালকুলেটর FY {fy}-এর নিয়মে হিসাব করে।'),
}
BLOCK = re.compile(r'[ \t]*<!-- ng-budget2027 -->.*?<!-- /ng-budget2027 -->\n', re.S)


def rel(lang, slug):
    return slug if lang == 'en' else f'{lang}/{slug}'


def rd(p):
    return open(os.path.join(REPO, p), encoding='utf-8').read()


def wr(p, s):
    if rd(p) != s:
        with open(os.path.join(REPO, p), 'w', encoding='utf-8', newline='') as f:
            f.write(s)
        return True
    return False


def card(lang, ind, calc):
    h, txt, extra = CARD[lang]
    if calc:
        txt += extra.format(fy=tax_rules.CURRENT['fy'])
    href = SLUG if lang == 'en' else f'/{lang}/{SLUG}'
    return (f'{ind}<!-- ng-budget2027 -->\n'
            f'{ind}<a class="card border-0 shadow-sm text-decoration-none mb-4" href="{href}">\n'
            f'{ind}    <div class="card-body"><h2 class="h6 mt-0 mb-1">{h} →</h2><p class="small text-body-secondary mb-0">{txt}</p></div></a>\n'
            f'{ind}<!-- /ng-budget2027 -->\n')


def cards(lang):
    changed = []
    # tax hub: above the grid of calculator cards
    f = rel(lang, 'tax-calculators.html')
    s = BLOCK.sub('', rd(f))
    if SHOW_CARDS:
        m = re.search(r'\n([ \t]*)<div class="row g-3 mb-4">', s[s.index('<h1'):])
        assert m, f + ': card grid not found'
        at = s.index('<h1') + m.start() + 1
        s = s[:at] + card(lang, m.group(1), False) + s[at:]
    changed += [f] if wr(f, s) else []
    # income tax calculator: first thing in the article under the calculator
    f = rel(lang, 'income-tax-calculator.html')
    s = BLOCK.sub('', rd(f))
    if SHOW_CARDS:
        m = re.search(r'<section class="ng-content">\s*<div class="container">\s*<div class="row">\s*'
                      r'<div class="col-12 col-lg-10">\n([ \t]*)', s)
        assert m, f + ': article column not found'
        at = m.end() - len(m.group(1))
        s = s[:at] + card(lang, m.group(1), True) + s[at:]
    changed += [f] if wr(f, s) else []
    return changed


def lastmod(lang):
    m = re.search(r'<meta property="article:modified_time" content="([^"]+)"', rd(rel(lang, SLUG + '.html')))
    assert m, 'article:modified_time missing on ' + rel(lang, SLUG + '.html')
    return m.group(1)


def sitemap_xml():
    s = re.sub(r'<url>\s*<loc>https://nivesguru\.in/(?:(?:hi|bn)/)?' + SLUG + r'</loc>.*?</url>\s*', '', rd('sitemap.xml'), flags=re.S)
    for lang in LANGS:
        m = re.search(r'<url>\s*<loc>' + re.escape(SITE + rel(lang, 'income-tax-calculator')) + r'</loc>.*?</url>\n', s, re.S)
        assert m, 'sitemap.xml: income tax calculator entry not found for ' + lang
        blk = (f'<url>\n  <loc>{SITE}{rel(lang, SLUG)}</loc>\n  <lastmod>{lastmod(lang)}</lastmod>\n'
               f'  <priority>{"0.80" if lang == "en" else "0.70"}</priority>\n</url>\n')
        s = s[:m.end()] + blk + s[m.end():]
    return wr('sitemap.xml', s)


def url_map():
    lines = [x for x in rd('docs/url-map.txt').split('\n') if not re.fullmatch(r'/(?:(?:hi|bn)/)?' + SLUG, x)]
    for lang in LANGS:
        k = lines.index('/' + rel(lang, 'income-tax-calculator')) + 1
        lines[k:k] = ['/' + rel(lang, SLUG)]
    return wr('docs/url-map.txt', '\n'.join(lines))


def h1(lang):
    m = re.search(r'<h1\b[^>]*>(.*?)</h1>', rd(rel(lang, SLUG + '.html')), re.S)
    return re.sub(r'\s+', ' ', m.group(1)).strip()


def sitemap_html():
    s = re.sub(r'\t\t\t<li class="lpage"><a href="https://nivesguru\.in/(?:(?:hi|bn)/)?' + SLUG + r'"[^\n]*</li>\n', '', rd('sitemap.html'))
    for lang in LANGS:
        m = re.search(r'<li class="lpage"><a href="' + re.escape(SITE + rel(lang, 'income-tax-calculator')) + r'"[^>]*>.*?</li>\n', s, re.S)
        assert m, 'sitemap.html: income tax calculator entry not found for ' + lang
        s = s[:m.end()] + f'\t\t\t<li class="lpage"><a href="{SITE}{rel(lang, SLUG)}">{h1(lang)}</a></li>\n' + s[m.end():]
    return wr('sitemap.html', s)


def llms():
    s = re.sub(r'- \[[^\]]*\]\(https://nivesguru\.in/' + SLUG + r'\)[^\n]*\n', '', rd('src/llms.njk'))
    m = re.search(r'- \[Income Tax Calculator\]\(https://nivesguru\.in/income-tax-calculator\)[^\n]*\n', s)
    assert m, 'src/llms.njk: income tax calculator line not found'
    line = (f'- [{h1("en")}](https://nivesguru.in/{SLUG}): slabs, rebate, standard deduction and deduction limits '
            'before and after the Budget, with tax on ₹8–30 lakh salaries (also in Hindi and Bengali)\n')
    return wr('src/llms.njk', s[:m.end()] + line + s[m.end():])


def main():
    have = [os.path.exists(os.path.join(REPO, rel(lang, SLUG + '.html'))) for lang in LANGS]
    if not any(have):
        print('budget_wire: budget-2027 not published yet, nothing to do')
        return
    if not all(have):
        sys.exit('budget_wire: only some of budget-2027.html, hi/budget-2027.html, bn/budget-2027.html exist: '
                 'run budget_day.sh')
    changed = [f for lang in LANGS for f in cards(lang)]
    changed += [f for f, fn in (('sitemap.xml', sitemap_xml), ('docs/url-map.txt', url_map),
                                ('sitemap.html', sitemap_html), ('src/llms.njk', llms)) if fn()]
    print(f'budget_wire: {len(changed)} file(s) changed' + (': ' + ', '.join(changed) if changed else ''))


if __name__ == '__main__':
    main()
