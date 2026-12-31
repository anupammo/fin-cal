import os
import json, re, subprocess, html as H
import tax_blocks

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import os, datetime
TODAY = os.environ.get('NG_DATE', '2026-11-06')
TODAY_TEXT = datetime.date.fromisoformat(TODAY).strftime('%-d %B %Y')
SITE = 'https://nivesguru.in/'

# Template pieces come from original pages in git (commit 0c320d5) so the look stays identical:
# the GST page for English, the PPF page for Hindi.
TEMPLATES = {'en': '0c320d5:gst-calculator.html', 'hi': '0c320d5:hi/ppf-calculator.html', 'bn': '0c320d5:bn/ppf-calculator.html'}


def _pieces(lang):
    tpl = subprocess.run(['git', '-C', REPO, 'show', TEMPLATES[lang]], capture_output=True, text=True, check=True).stdout
    top = tpl[:tpl.index('<!-- JSON-LD markup')]  # first JSON-LD comment: drop all of the template page's own schema
    style = tpl[tpl.index('<meta name="msapplication-TileColor"'):tpl.index('</head>')]
    style = re.sub(r'\s*<link rel="canonical"[^>]*>', '', style)
    style = re.sub(r'\s*<link rel="alternate"[^>]*hreflang[^>]*>', '', style)
    style = re.sub(r'\s*<!-- Multilingual[^>]*-->', '', style)
    nav_end = tpl.index('</nav>', tpl.index('<nav class="navbar')) + len('</nav>')
    nav = tpl[tpl.index('<body>'):tpl.index('<div class="container', nav_end)]
    nav = nav.replace('<header id="public-provident-fund-calculator">', '<header id="calculator">')  # bn template kept its PPF anchor
    start = tpl.index('<section class="internal-links') if '<section class="internal-links' in tpl else tpl.index('<footer')
    links_footer = tpl[start:tpl.index('</footer>') + len('</footer>')]
    links_footer = re.sub(r'(&copy;?|©)(\s*)20\d\d', lambda m: m.group(1) + m.group(2) + TODAY[:4], links_footer)
    # Footer credit: the old "Co-sponsored by Wheelguru" line now credits anupammondal.in (en/hi/bn wording)
    pre, post = {'en': ('A product of ', ''), 'hi': ('', ' की एक पेशकश'), 'bn': ('', '-এর একটি উদ্যোগ')}[lang]
    links_footer = re.sub(
        r'(?:&copy;?|©)\s*(20\d\d)\s*\|\s*(?:Co-Sponserd -|Co-sponsored by|सह-प्रायोजक -|সহযোগী -)\s*<a class="([^"]+)" href="https://wheelguru\.in" target="_blank">Wheelguru</a>',
        lambda m: (f'&copy; <span class="ng-year">{m.group(1)}</span> | {pre}<a class="{m.group(2)}" href="https://anupammondal.in/" target="_blank" '
                   f'rel="noopener" title="Anupam Mondal: apps, plugins and SaaS products">anupammondal.in</a>{post}'), links_footer)
    if lang != 'en':
        # Sub-folder pages: make root assets absolute so they resolve from /hi/
        fix = lambda t: re.sub(r'\b(href|src)="(?!https?:|/|#|\.\./|\./|mailto:|tel:)([^"]+\.(?:png|ico|json|xml|svg|webp|jpe?g|css|js))"', r'\1="/\2"', t)
        top, style, nav, links_footer = fix(top), fix(style), fix(nav), fix(links_footer)
        top = top.replace('<html lang="en">', f'<html lang="{lang}">')
    style = style.replace('favicon-icon-', 'apple-icon-')  # the bn template points at icon files that never existed
    return dict(TOP=top, STYLE=style, NAV=nav, LINKS_FOOTER=links_footer)


PIECES = {lang: _pieces(lang) for lang in TEMPLATES}
TOP, STYLE, NAV, LINKS_FOOTER = (PIECES['en'][k] for k in ('TOP', 'STYLE', 'NAV', 'LINKS_FOOTER'))

HI_MONTHS = ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर']
BN_MONTHS = ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর']
_d = datetime.date.fromisoformat(TODAY)
LABELS = {
    'en': dict(home='Home', share='Share on WhatsApp', share_text='free & accurate', print='Print / Save PDF',
               updated=f'Updated {TODAY_TEXT}', author='Author', faq='Frequently asked questions',
               disclaimer='Disclaimer: Results are estimates for planning. Tax and scheme rules change; confirm with official sources or a qualified advisor before acting.',
               locale='en_IN', inlang='en-IN', name='Anupam Mondal'),
    'hi': dict(home='होम', share='WhatsApp पर शेयर करें', share_text='मुफ़्त और सटीक', print='प्रिंट / PDF सेव करें',
               updated=f'अपडेट: {_d.day} {HI_MONTHS[_d.month - 1]} {_d.year}', author='लेखक', faq='अक्सर पूछे जाने वाले सवाल',
               disclaimer='अस्वीकरण: परिणाम योजना बनाने के लिए अनुमान हैं। टैक्स और योजनाओं के नियम बदलते रहते हैं; कोई भी कदम उठाने से पहले आधिकारिक स्रोत या किसी योग्य सलाहकार से पुष्टि करें।',
               locale='hi_IN', inlang='hi-IN', name='अनुपम मंडल'),
    'bn': dict(home='হোম', share='WhatsApp-এ শেয়ার করুন', share_text='বিনামূল্যে, নির্ভুল হিসাব', print='প্রিন্ট / PDF সেভ করুন',
               updated=f'আপডেট: {_d.day} {BN_MONTHS[_d.month - 1]} {_d.year}', author='লেখক', faq='সাধারণ প্রশ্নোত্তর',
               disclaimer='সতর্কতা: এখানে দেখানো ফল পরিকল্পনার জন্য আনুমানিক হিসাব। সুদের হার ও প্রকল্পের নিয়ম বদলায়; কোনো সিদ্ধান্ত নেওয়ার আগে পোস্ট অফিস, ব্যাংক বা যোগ্য পরামর্শদাতার কাছ থেকে মিলিয়ে নিন।',
               locale='bn_IN', inlang='bn-IN', name='অনুপম মণ্ডল'),
}

BOOTSTRAP_JS = '''    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"
        integrity="sha384-kenU1KFdBIe4zVF0s0G1M5b4hcpxyD9F7jL+jjXkk+Q2h455rYXK/7HAuoJl+0I4"
        crossorigin="anonymous"></script>
'''

EXPECT = '    <link rel="expect" href="#ng-calc-ready" blocking="render">\n'  # first paint waits for the calculator, not the page
EXTRA_CSS = ''  # component styles now live in /assets/css/theme.css


def esc(s):
    return H.escape(s, quote=True)


def ld(obj):
    return '    <script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n    </script>\n'


def field(id, label, value, mn, mx, step, prefix='₹', suffix='', slider=True, help=''):
    """Number box + optional slider kept in sync."""
    pre = f'<span class="input-group-text">{prefix}</span>' if prefix else ''
    suf = f'<span class="input-group-text">{suffix}</span>' if suffix else ''
    rng = (f'\n            <input type="range" class="form-range" id="{id}R" data-sync="{id}" '
           f'min="{mn}" max="{mx}" step="{step}" value="{value}" aria-label="{esc(label)} slider">') if slider else ''
    hp = f'\n            <div class="form-text">{help}</div>' if help else ''
    sync = f' data-sync="{id}R"' if slider else ''
    return f'''        <div class="mb-3">
            <label class="form-label" for="{id}">{label}</label>
            <div class="input-group">{pre}<input type="number" inputmode="decimal" class="form-control" id="{id}"{sync}
                min="0" step="any" value="{value}">{suf}</div>{rng}{hp}
        </div>
'''


def select(id, label, options, selected=None):
    opts = ''.join(f'<option value="{v}"{" selected" if v == selected else ""}>{t}</option>' for v, t in options)
    return f'''        <div class="mb-3">
            <label class="form-label" for="{id}">{label}</label>
            <select class="form-select" id="{id}">{opts}</select>
        </div>
'''


def check(id, label, checked=True):
    return f'''        <div class="form-check form-switch mb-3">
            <input class="form-check-input" type="checkbox" role="switch" id="{id}"{" checked" if checked else ""}>
            <label class="form-check-label" for="{id}">{label}</label>
        </div>
'''


def faq_html(faqs):
    items = []
    for i, (q, a) in enumerate(faqs):
        items.append(f'''                    <h3>{esc(q)}</h3>
                    <p>{a}</p>''')
    return '\n'.join(items)


def strip_tags(s):
    return re.sub(r'<[^>]+>', '', s)


def page(p):
    lang = p.get('lang', 'en')
    # Tax-rule tables and notes between <!-- taxrules:NAME --> markers come from tax_rules.py
    p = dict(p, content=tax_blocks.apply(p.get('content', ''), lang))
    L = LABELS[lang]
    P = PIECES[lang]
    prefix = '' if lang == 'en' else lang + '/'
    url = SITE + prefix + p['slug']
    alts = ''.join(f'\n    <link rel="alternate" href="{SITE}{"" if a == "en" else a + "/"}{p["slug"]}" hreflang="{a}" />' for a in p.get('alternates', []))
    if p.get('alternates'):
        alts += f'\n    <link rel="alternate" href="{SITE}{p["slug"]}" hreflang="x-default" />'
    img = p.get('image', SITE + 'res/meta/' + p['slug'] + '.png')
    schema = ''
    schema += ld({
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": p['app_name'], "url": url, "applicationCategory": "FinanceApplication",
        "operatingSystem": "Any", "inLanguage": L['inlang'], "description": p['description'],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
        "publisher": {"@type": "Organization", "name": "Nivesguru", "url": SITE}})
    schema += ld({
        "@context": "https://schema.org", "@type": "Article", "headline": p['h1'], "url": url,
        "image": [img], "datePublished": p.get('published', TODAY + 'T10:00:00+05:30'),
        "dateModified": TODAY + 'T10:00:00+05:30',
        "author": {"@type": "Person", "name": L['name'], "url": "https://anupammondal.in"},
        "publisher": {"@type": "Organization", "name": "Nivesguru",
                      "logo": {"@type": "ImageObject", "url": SITE + "android-icon-192x192.png"}}})
    schema += ld({
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": p['crumb'], "item": url}]})
    schema += ld({
        "@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in p['faqs']]})

    t, d = esc(p['title']), esc(p['description'])
    head = f'''{P['TOP']}<!-- JSON-LD markup -->
{schema}    <!-- Primary Meta Tags -->
    <title>{t}</title>
    <meta name="title" content="{t}">
    <meta name="description" content="{d}">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Nivesguru">
    <meta property="og:locale" content="{L['locale']}">
    <meta property="og:url" content="{url}">
    <meta property="og:title" content="{t}">
    <meta property="og:description" content="{d}">
    <meta property="og:image" content="{img}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:site" content="@Nivesguru">
    <meta name="twitter:title" content="{t}">
    <meta name="twitter:description" content="{d}">
    <meta name="twitter:image" content="{img}">
    <meta property="article:modified_time" content="{TODAY}T10:00:00+05:30">
    {P['STYLE'].strip()}
    <link rel="canonical" href="{url}">{alts}
{p.get('extra_head', '')}{EXTRA_CSS}{EXPECT if 'NG.bind(' in (p.get('script') or '') else ''}</head>
'''
    share_text = esc(f"{p['app_name']} – {L['share_text']}: {url}")
    from urllib.parse import quote
    wa = 'https://wa.me/?text=' + quote(f"{p['app_name']} – {L['share_text']}: {url}")
    if p.get('app_html'):
        main = f'''                <div class="row g-3">
                    <div class="col-12">
                        <nav aria-label="breadcrumb">
                            <ol class="breadcrumb mb-2">
                                <li class="breadcrumb-item"><a href="./">{L['home']}</a></li>
                                <li class="breadcrumb-item active" aria-current="page">{esc(p['crumb'])}</li>
                            </ol>
                        </nav>
                        <h1 class="lead fs-3 mb-1">{esc(p['h1'])}</h1>
                        <p class="text-muted small mb-3">{p['tagline']}</p>
{p['app_html']}
                    </div>
                </div>
'''
    else:
        main = f'''                <div class="row g-3">
                    <div class="col-lg-6 col-12">
                        <div class="card shadow h-100 border-0">
                            <div class="card-body p-4 p-md-5">
                                <nav aria-label="breadcrumb">
                                    <ol class="breadcrumb">
                                        <li class="breadcrumb-item"><a href="./">{L['home']}</a></li>
                                        <li class="breadcrumb-item active" aria-current="page">{esc(p['crumb'])}</li>
                                    </ol>
                                </nav>
                                <h1 class="lead fs-3 mb-2">{esc(p['h1'])}</h1>
                                <p class="text-muted small mb-4">{p['tagline']}</p>
                                <form class="ng-calc" onsubmit="return false">
{p['form']}                                </form>
                            </div>
                        </div>
                    </div>
                    <div class="col-lg-6 col-12">
                        <div class="card shadow h-100 border-0">
                            <div class="card-body p-4 p-md-5" aria-live="polite">
{p['result']}
                                <div class="ng-share mt-4 pt-3 border-top">
                                    <a class="btn btn-success btn-sm rounded-pill px-3" href="{wa}" target="_blank" rel="noopener">{L['share']}</a>
                                    <button type="button" class="btn btn-outline-secondary btn-sm rounded-pill px-3" onclick="window.print()">{L['print']}</button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
'''
    scripts = p.get('scripts') or ['/calc-core.js']
    dfr = ' defer' if p.get('defer') else ''
    script_tags = ''.join(f'    <script src="{x}"{dfr}></script>\n' for x in scripts)
    inline = f"    <script>\n{p['script']}\n    </script>\n" if p.get('script') else ''
    # Language menu (shown on phones): point each language at this page, or that language's home page.
    alt = set(p.get('alternates', [])) | {lang}
    lang_href = {'en': ('/' + p['slug']) if 'en' in alt else '/', 'hi': ('/hi/' + p['slug']) if 'hi' in alt else '/hi/',
                 'bn': ('/bn/' + p['slug']) if 'bn' in alt else '/bn/'}
    nav = re.sub(r'(<a class="dropdown-item" href=")[^"]*(">)(English|हिंदी|বাংলা)(</a>)',
                 lambda m: m.group(1) + lang_href[{'English': 'en', 'हिंदी': 'hi', 'বাংলা': 'bn'}[m.group(3)]] + m.group(2) + m.group(3) + m.group(4), P['NAV'])
    body = f'''{nav}<div class="container py-5">
{main}                <div class="row">
                    <div class="col-12">
                        <div class="card shadow border-0 my-3">
                            <div class="card-body px-4 px-md-5 small">
                                <time datetime="{TODAY}">{L['updated']}</time> · {L['author']}: <a
                                    href="https://anupammondal.in" title="Posts by Anupam Mondal" rel="author">{L['name']}</a>
                                · {p.get('basis', 'Rules as applicable for FY 2026-27')}
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </header>
    <!-- ng-early-calc -->
{script_tags}{inline}    <span id="ng-calc-ready" hidden></span>
    <section class="ng-content">
        <div class="container">
            <div class="row">
                <div class="col-12 col-lg-10">
{p['content']}
                    <h2 id="faq">{L['faq']}</h2>
{faq_html(p['faqs'])}
                    <p class="small text-muted mt-5">{L['disclaimer']}</p>
                </div>
            </div>
        </div>
    </section>
    {P['LINKS_FOOTER']}
{BOOTSTRAP_JS}    <script src="/app.js"></script>
</body>
</html>
'''
    out = head + body
    # The old template's link-block titles are h4 straight after h2s; keep the heading order valid.
    out = re.sub(r'<h4 class="fs-6 ps-3 mt-3">(.*?)</h4>', r'<h2 class="fs-6 ps-3 mt-3">\1</h2>', out)
    with open(f"{REPO}/{prefix}{p['slug']}.html", 'w', encoding='utf-8') as f:
        f.write(out)
    return out
