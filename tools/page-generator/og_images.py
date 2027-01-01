#!/usr/bin/env python3
"""Share (link-preview) images and share meta tags for every page, in English, Hindi and Bengali.

For each page it:
  1. builds an image spec from the page itself (short title from the h1/og:title, a category from the
     slug, one supporting line taken from the page: its "Current rate" line, its heading/title tail or the
     first sentence of its meta description; wish pages use their occasion palette, motif and date),
  2. renders res/og/<lang>/<slug>.jpg (1200x630, progressive JPEG < 200 KB) with tools/og/render.cjs
     (Playwright + tools/og/template.html), but only when the spec changed (res/og/manifest.json keeps
     slug -> content hash; a re-run with nothing changed renders 0 images and writes 0 files),
  3. rewrites the page's og:* / twitter:* tags into one clean block (og:title/og:description keep their
     existing values; og:image carries ?v=<hash> so WhatsApp/Facebook refetch changed images).

Run from anywhere:  python3 tools/page-generator/og_images.py [--force] [--only en/ppf-calculator ...]
It runs near the end of build_taxseason.sh, after every step that rewrites <head>.
"""
import glob, hashlib, html, json, os, re, shutil, subprocess, sys, tempfile
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OG_DIR = os.path.join(ROOT, 'res', 'og')
MANIFEST = os.path.join(OG_DIR, 'manifest.json')
ENGINE = [os.path.join(ROOT, 'tools', 'og', f) for f in ('template.html', 'render.cjs')]
SITE = 'https://nivesguru.in'
LANGS = ('en', 'hi', 'bn')
LOCALE = {'en': 'en_IN', 'hi': 'hi_IN', 'bn': 'bn_IN'}
SPEC_VERSION = 3
SKIP = {'404', 'offline', 'google843786092a7f748f', 'hdu16dvs7z7j2wf1um4dj8md16j4v0'}

# ---------------------------------------------------------------- categories
CAT = {  # key: (icon, tile gradient, eyebrow colour on the light background)
    'investment': ('investment', ('#2563eb', '#1e3a8a'), '#1d4ed8'),
    'savings':    ('savings',    ('#16a34a', '#14532d'), '#15803d'),
    'postoffice': ('postoffice', ('#e11d48', '#881337'), '#be123c'),
    'bank':       ('bank',       ('#0891b2', '#164e63'), '#0e7490'),
    'loan':       ('loan',       ('#f97316', '#9a3412'), '#c2410c'),
    'tax':        ('tax',        ('#7c3aed', '#4c1d95'), '#6d28d9'),
    'salary':     ('salary',     ('#d97706', '#78350f'), '#b45309'),
    'retirement': ('retirement', ('#0d9488', '#134e4a'), '#0f766e'),
    'insurance':  ('insurance',  ('#4f46e5', '#312e81'), '#4338ca'),
    'schemes':    ('bank',       ('#047857', '#064e3b'), '#047857'),   # government schemes: the pillared-building icon
    'hub':        ('hub',        ('#ff9933', '#c2410c'), '#ffc27a'),
    'info':       ('info',       ('#ff9933', '#c2410c'), '#ffc27a'),
    'home':       ('home',       ('#ff9933', '#c2410c'), '#ffc27a'),
    'wishes':     ('wishes',     None, None),
}
EYEBROW = {
    'investment': ('Investment calculator', 'निवेश कैलकुलेटर', 'বিনিয়োগ ক্যালকুলেটর'),
    'savings':    ('Savings scheme calculator', 'बचत योजना कैलकुलेटर', 'সঞ্চয় প্রকল্প ক্যালকুলেটর'),
    'postoffice': ('Post office scheme calculator', 'पोस्ट ऑफ़िस योजना कैलकुलेटर', 'পোস্ট অফিস প্রকল্প ক্যালকুলেটর'),
    'bank':       ('Bank deposit calculator', 'बैंक जमा कैलकुलेटर', 'ব্যাংক আমানত ক্যালকুলেটর'),
    'loan':       ('Loan & EMI calculator', 'लोन और EMI कैलकुलेटर', 'লোন ও EMI ক্যালকুলেটর'),
    'tax':        ('Tax calculator', 'टैक्स कैलकुलेटर', 'ট্যাক্স ক্যালকুলেটর'),
    'salary':     ('Salary & work calculator', 'सैलरी और नौकरी कैलकुलेटर', 'বেতন ও চাকরি ক্যালকুলেটর'),
    'retirement': ('Retirement & pension calculator', 'रिटायरमेंट और पेंशन कैलकुलेटर', 'অবসর ও পেনশন ক্যালকুলেটর'),
    'insurance':  ('Government insurance scheme', 'सरकारी बीमा योजना', 'সরকারি বিমা প্রকল্প'),
    'schemes':    ('Government scheme guide', 'सरकारी योजना गाइड', 'সরকারি প্রকল্প গাইড'),
    'hub':        ('Free calculator guide', 'मुफ़्त कैलकुलेटर गाइड', 'বিনামূল্যে ক্যালকুলেটর গাইড'),
    'info':       ('Nivesguru', 'Nivesguru', 'Nivesguru'),
    'home':       ('Free money calculators for India', 'भारत के लिए मुफ़्त मनी कैलकुलेटर', 'ভারতের জন্য বিনামূল্যে মানি ক্যালকুলেটর'),
    'wishes':     ('Festival wishes & cards', 'शुभकामनाएं और कार्ड', 'শুভেচ্ছা ও কার্ড'),
}
CHIPS = {
    'calc':  (('Free', 'No sign-up', 'Private'), ('मुफ़्त', 'बिना साइन-अप', 'डेटा निजी'), ('বিনামূল্যে', 'সাইন-আপ নেই', 'তথ্য গোপন')),
    'brand': (('Free', 'English · हिंदी · বাংলা'), ('मुफ़्त', 'English · हिंदी · বাংলা'), ('বিনামূল্যে', 'English · हिंदी · বাংলা')),
    'scheme': (('Free', 'Official sources', 'No sign-up'), ('मुफ़्त', 'आधिकारिक स्रोत', 'बिना साइन-अप'), ('বিনামূল্যে', 'সরকারি সূত্র', 'সাইন-আপ নেই')),
    'wish':  (('Free card maker', 'Add your name'), ('मुफ़्त कार्ड मेकर', 'अपना नाम जोड़ें'), ('ফ্রি কার্ড মেকার', 'নিজের নাম যোগ করুন')),
}
ALT_SUFFIX = ' — Nivesguru'
INFO = {'about-us', 'contact-us', 'faq-page', 'editorial-policy', 'privacy-policy', 'terms-and-conditions',
        'services', 'sitemap'}


def category(slug):
    s = slug
    if s == 'index':
        return 'home'
    if s.endswith('-wishes') or s == 'wishes':
        return 'wishes'
    if s.endswith('-scheme-guide') or s.endswith('-government-schemes') or s in ('government-schemes', 'scheme-finder'):
        return 'schemes'
    if s in INFO:
        return 'info'
    if s.endswith('-calculators') or s == 'money-hub':
        return 'hub'
    if 'pmjjby' in s or 'pmsby' in s:
        return 'insurance'
    if s.startswith('post-office'):
        return 'postoffice'
    if any(k in s for k in ('ppf', 'sukanya', 'nsc', 'kvp', 'mssc', 'scss')):
        return 'savings'
    if any(k in s for k in ('retirement', 'nps', 'apy', 'epf')):
        return 'retirement'
    if 'loan' in s or s.startswith('emi-'):
        return 'loan'
    if any(k in s for k in ('tax', 'tds', 'gst', 'vat', 'rent-receipt', '80c', '80d', 'budget')):
        return 'tax'
    if any(k in s for k in ('salary', 'da-calc', 'gratuity', 'leave-encash', 'hra')):
        return 'salary'
    if re.search(r'(^|-)(fd|rd|sb)-calculator$', s) or s.startswith('bank-') or s in ('fixed-deposit-fd-calculator',):
        return 'bank'
    return 'investment'


# Short English titles where the page's own heading is long or keyword-stuffed. Each is the page's
# own h1/og:title, trimmed to its name (no new claims).
EN_SHORT = {
    'index': 'Investment & tax calculators for every money decision',
    'about-us': 'About Nivesguru',
    'contact-us': 'Contact Nivesguru',
    'faq-page': 'Frequently Asked Questions',
    'privacy-policy': 'Privacy Policy',
    'terms-and-conditions': 'Terms and Conditions',
    'services': 'Services we provide',
    'sitemap': 'Site Map',
    'apy-calculator': 'APY Calculator: Atal Pension Yojana',
    'bank-balance-check': 'Bank Balance Check Number',
    'bob-fd-calculator': 'Bank of Baroda FD Calculator',
    'bob-rd-calculator': 'Bank of Baroda RD Calculator',
    'bob-sb-calculator': 'Bank of Baroda Savings Interest Calculator',
    'boi-fd-calculator': 'Bank of India FD Calculator',
    'boi-rd-calculator': 'Bank of India RD Calculator',
    'boi-sb-calculator': 'Bank of India Savings Interest Calculator',
    'capital-gain-tax-calculator': 'Capital Gain Tax Calculator',
    'compound-interest-calculator': 'Compound Interest Calculator',
    'da-calculator': 'DA Calculator: Dearness Allowance & Arrears',
    'emi-calculator-online': 'EMI Calculator',
    'epf-calculator': 'EPF Calculator',
    'fixed-deposit-fd-calculator': 'FD Calculator: Fixed Deposit Maturity & Interest',
    'gratuity-calculator': 'Gratuity Calculator',
    'gst-calculator': 'GST Calculator',
    'hra-calculator': 'HRA Calculator',
    'inflation-calculator-india': 'Inflation Calculator India',
    'kvp-calculator': 'KVP Calculator: Kisan Vikas Patra',
    'lumpsum-calculator-online': 'Lumpsum Calculator',
    'mahila-samman-savings-certificate-mssc-calculator': 'Mahila Samman Savings Certificate (MSSC) Calculator',
    'national-pension-system-nps-calculator': 'NPS Calculator: National Pension System',
    'national-savings-certificate-nsc-calculator': 'NSC Calculator: National Savings Certificate',
    'pnb-fd-calculator': 'PNB FD Calculator',
    'pnb-rd-calculator': 'PNB RD Calculator',
    'pnb-sb-calculator': 'PNB Savings Account Interest Calculator',
    'post-office-monthly-income-scheme-calculator': 'Post Office MIS Calculator',
    'post-office-monthly-income-scheme-mis-calculator': 'Post Office Monthly Income Scheme (MIS) Calculator',
    'post-office-time-deposit-td-calculator': 'Post Office Time Deposit (TD) Calculator',
    'ppf-calculator': 'PPF Calculator: Public Provident Fund',
    'pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator': 'PMJJBY Calculator',
    'pradhan-mantri-suraksha-bima-yojana-pmsby-calculator': 'PMSBY Calculator',
    'rd-calculator': 'RD Calculator: Recurring Deposit',
    'retirement-calculator': 'Retirement Calculator',
    'sb-calculator': 'Savings Account Interest Calculator',
    'sbi-fd-calculator': 'SBI FD Calculator',
    'sbi-rd-calculator': 'SBI RD Calculator',
    'sbi-sb-calculator': 'SBI Savings Account Interest Calculator',
    'scss-interest-rate-calculator': 'SCSS Interest Rate Calculator',
    'senior-citizens-savings-scheme-scss-calculator': 'Senior Citizens Savings Scheme (SCSS) Calculator',
    'service-tax-calculator': 'Service Tax Calculator',
    'sgb-calculator': 'Sovereign Gold Bond (SGB) Calculator',
    'simple-interest-calculator': 'Simple Interest Calculator',
    'sovereign-gold-bond-calculator': 'Sovereign Gold Bond Calculator',
    'sukanya-samriddhi-yojana-ssy-calculator': 'Sukanya Samriddhi Yojana (SSY) Calculator',
    'swp-calculator-online': 'SWP Calculator: Systematic Withdrawal Plan',
    'systematic-investment-plan-sip-return-calculator': 'SIP Return Calculator',
    'tds-calculator': 'TDS Calculator',
    'ubi-fd-calculator': 'Union Bank of India FD Calculator',
    'ubi-rd-calculator': 'Union Bank of India RD Calculator',
    'ubi-sb-calculator': 'Union Bank of India Savings Interest Calculator',
    'vat-calculator': 'VAT Calculator',
    'xirr-calculator': 'XIRR Calculator',
    'cagr-calculator': 'CAGR Calculator: Compound Annual Growth Rate',
    'gst-calculator': 'GST Calculator',
    'salary-calculator': 'In-Hand Salary Calculator',
    'wishes': 'Festival Wishes and Cards',
}

MONTHS = {
    'en': 'January February March April May June July August September October November December'.split(),
    'hi': 'जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर'.split(),
    'bn': 'জানুয়ারি ফেব্রুয়ারি মার্চ এপ্রিল মে জুন জুলাই আগস্ট সেপ্টেম্বর অক্টোবর নভেম্বর ডিসেম্বর'.split(),
}
DAYS = {
    'en': 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(),
    'hi': 'सोमवार मंगलवार बुधवार गुरुवार शुक्रवार शनिवार रविवार'.split(),
    'bn': 'সোমবার মঙ্গলবার বুধবার বৃহস্পতিবার শুক্রবার শনিবার রবিবার'.split(),
}
COUNT = {'en': (r'(\d+) Messages', '{} messages'), 'hi': (r'(\d+) संदेश', '{} संदेश'), 'bn': (r'(\d+)টি বার্তা', '{}টি বার্তা')}

# ---------------------------------------------------------------- page parsing
META_RE = re.compile(r'[ \t]*<meta\b(?:[^>"\']|"[^"]*"|\'[^\']*\')*>[ \t]*\n?', re.I)
ATTR_RE = re.compile(r'([\w:-]+)\s*=\s*"([^"]*)"', re.S)
OLD_COMMENT_RE = re.compile(r'[ \t]*<!--\s*(?:Open Graph[^>]*?|Twitter|Share preview[^>]*?)\s*-->[ \t]*\n?', re.I)


def text(s):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def attrs(tag):
    return {k.lower(): v for k, v in ATTR_RE.findall(tag)}


def strip_brand(s):
    s = re.sub(r'\s*\|\s*Niv(?:es|ess)guru\b.*$', '', s, flags=re.I)
    s = re.sub(r'\s*[-–—]\s*Nivesguru\s*$', '', s, flags=re.I)
    s = re.sub(r'\s+(?:by|from)\s+Nivesguru\b', '', s, flags=re.I)
    return s.strip(' |–—-')


def split_head(s):
    """'X — tail', 'X: tail' -> ('X', 'tail')."""
    m = re.match(r'^(.{4,}?)\s+[—–-]\s+(.+)$', s)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    m = re.match(r'^(.{4,}?):\s+(.+)$', s)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return s, ''


def first_sentence(d, limit=150):
    """The description's first sentence (two if the first is a short label), cut at a clause boundary
    when too long; never mid-word, never an ellipsis."""
    sents = re.findall(r'.+?(?:[.!?।](?=\s|$)|$)', d.strip())
    sents = [x.strip() for x in sents if x.strip()]
    if not sents:
        return ''
    s = sents[0]
    if len(s) < 45 and len(sents) > 1 and len(s) + 1 + len(sents[1]) <= limit:
        s = s + ' ' + sents[1]
    if len(s) > limit:
        cut = max(s.rfind(c, 0, limit) for c in (',', ';', ':', ' —', ' –', ' that ', ' which ', ' where ', ' so that '))
        s = s[:cut] if cut > 40 else ''
    s = s.strip(' ,;:—–')
    if re.match(r'(?i)^(generated by|welcome to)\b', s):
        return ''
    return s


def parse(path):
    raw = open(path, encoding='utf-8').read()
    hi = raw.find('</head>')
    if hi < 0:
        return None
    head = raw[:hi]
    if re.search(r'http-equiv="refresh"', head, re.I):
        return None                                      # redirect stub
    rel = os.path.relpath(path, ROOT).replace(os.sep, '/')
    lang = rel.split('/')[0] if '/' in rel else 'en'
    slug = os.path.basename(path)[:-5]
    metas = {}
    for m in META_RE.finditer(head):
        a = attrs(m.group(0))
        key = (a.get('property') or a.get('name') or '').lower()
        if key and key not in metas:
            metas[key] = a.get('content', '')
    t = re.search(r'<title>(.*?)</title>', head, re.S)
    can = re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]*)"', head) or \
          re.search(r'<link\b[^>]*href="([^"]*)"[^>]*rel="canonical"', head)
    hreflangs = []
    for m in re.finditer(r'<link\b[^>]*hreflang="([a-zA-Z-]+)"', head):
        if m.group(1) in LANGS and m.group(1) not in hreflangs:
            hreflangs.append(m.group(1))
    h1 = re.search(r'<h1\b[^>]*>(.*?)</h1>', raw, re.S)
    rc = re.search(r'<p class="ng-ratecheck[^"]*"[^>]*>(.*?)</p>', raw, re.S)
    cfg = re.search(r'<script type="application/json" id="ng-wish-cfg">(.*?)</script>', raw, re.S)
    lead = ''
    if h1:
        lp = re.search(r'<p\b[^>]*>(.*?)</p>', raw[h1.end():h1.end() + 3000], re.S)
        lead = text(lp.group(1)) if lp else ''
    return dict(path=path, rel=rel, raw=raw, head_end=hi, lang=lang, slug=slug, metas=metas,
                title_raw=(t.group(1).strip() if t else ''), canonical=(can.group(1) if can else ''),
                hreflangs=hreflangs, h1=text(h1.group(1)) if h1 else '',
                ratecheck=rc.group(1) if rc else '', lead=lead, wishcfg=json.loads(cfg.group(1)) if cfg else None,
                robots=metas.get('robots', ''))


# ---------------------------------------------------------------- spec
def rate_line(p):
    if not p['ratecheck']:
        return ''
    s = p['ratecheck']
    s = re.split(r'(?<=[.।])\s', s, maxsplit=1)[0]         # first sentence: "Current rate: <b>7.1% a year</b> for …"
    s = re.sub(r'<(?!/?b>)[^>]+>', '', s).strip().rstrip('.।').strip()
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r' for ((?:January|April|July|October)[–-]\w+ \d{4})$', r' · \1', s)
    return s


def wish_date(p):
    iso = (p['wishcfg'] or {}).get('iso')
    if not iso:
        return ''
    try:
        d = date.fromisoformat(iso)
    except ValueError:
        return ''
    L = p['lang']
    return f"{DAYS[L][d.weekday()]}, {d.day} {MONTHS[L][d.month - 1]} {d.year}"


def esc_html(s):
    return html.escape(s, quote=False)


def build_spec(p):
    L, slug = p['lang'], p['slug']
    li = LANGS.index(L)
    cat = category(slug)
    title_txt = strip_brand(text(p['metas'].get('og:title') or p['title_raw']))
    desc_txt = text(p['metas'].get('description') or p['metas'].get('og:description') or '')
    h1 = strip_brand(p['h1'])
    h1_head, h1_tail = split_head(h1) if h1 else ('', '')
    t_head, t_tail = split_head(title_txt)
    t_head = re.sub(r'\s+20\d\d$', '', t_head) if cat != 'wishes' else t_head

    titles = []
    if cat == 'wishes':
        titles = [h1 or title_txt, t_head]
    elif L == 'en' and slug in EN_SHORT:
        titles = [EN_SHORT[slug], h1_head, t_head]
    elif L == 'en':
        # English SEO titles are cleaner than the older h1s: "Axis Bank FD Calculator 2027: Maturity…"
        titles = [t_head if len(t_head) >= 12 else title_txt, h1_head]
    else:
        titles = [h1_head if len(h1_head) >= 6 else (h1 or t_head), t_head]
    if cat == 'home' and L != 'en':
        titles = [h1 or t_head, h1_head, t_head]
    seen, tl = set(), []
    for t in titles:
        t = (t or '').strip()
        if t and t not in seen:
            seen.add(t); tl.append(t)

    supports = []
    if cat == 'wishes':
        bits = [b for b in (wish_date(p),) if b]
        m = re.search(COUNT[L][0], p['metas'].get('og:title') or p['title_raw'])
        if m:
            bits.append(COUNT[L][1].format(m.group(1)))
        if bits:
            supports.append(esc_html(' · '.join(bits)))
        if slug == 'wishes' and p['lead']:
            supports.insert(0, esc_html(first_sentence(p['lead'])))
        if slug == 'wishes' or not bits:
            fs = first_sentence(desc_txt)
            if fs:
                supports.append(esc_html(fs))
    else:
        rl = rate_line(p)
        if rl:
            supports.append(rl)
        if cat == 'info':
            # site pages: complete sentences only, description first
            for src in (desc_txt, p['lead']):
                fs = first_sentence(src)
                if fs and re.search(r'[.!?।]$', fs):
                    supports.append(esc_html(fs))
            tails = []
        elif cat in ('home', 'hub') and p['lead']:
            supports.append(esc_html(first_sentence(p['lead'])))
        if cat != 'info':
            tails = [h1_tail, t_tail] if L != 'en' else [t_tail if len(tl[0]) < len(title_txt) else '', h1_tail]
        if L == 'en' and cat not in ('home', 'hub', 'info'):
            fs = first_sentence(desc_txt)
            if fs:
                supports.append(esc_html(fs))
        for tail in tails:
            tail = strip_brand(tail)
            if 12 <= len(tail) <= 110 and not re.match(r'(?i)(free|by |generated by|plan financial)', tail):
                supports.append(esc_html(tail))
        fs = first_sentence(desc_txt)
        if fs and cat != 'info':
            supports.append(esc_html(fs))
    # no phone numbers or e-mail addresses on a share image
    supports = [x for x in supports if not re.search(r'\d{8,}|@', x)]
    # a supporting line that only repeats the title goes last
    norm = lambda x: re.sub(r'[^\w]+', ' ', html.unescape(x)).strip().lower()
    t0 = norm(tl[0]) if tl else ''
    echo = lambda x: (norm(x).startswith(t0[:18]) and len(norm(x)) < len(t0) + 25) or norm(x) in t0
    supports = [s for s in supports if s and not echo(s)] + [s for s in supports if s and echo(s)]
    # keep a ' · ' separator at the end of a line, never at the start of the next one
    supports = list(dict.fromkeys(x.replace(' · ', '\u00a0· ') for x in supports))

    spec = dict(v=SPEC_VERSION, key=f'{L}/{slug}', lang=L, titles=tl, supports=supports,
                eyebrow=EYEBROW[cat][li])
    if cat == 'wishes':
        cfg = p['wishcfg'] or {}
        pal = cfg.get('palettes', [['#4c1d95', '#be185d', '#ffffff', '#fde68a']])[0]
        a, b = ensure_contrast(pal[0]), ensure_contrast(pal[1])
        spec.update(variant='festive', palette=[a, b, '#ffffff', pal[3]], motif=cfg.get('motif', 'confetti'),
                    eyebrowColor=pal[3], chips=list(CHIPS['wish'][li]), maxTitle=84, minTitle=48)
    else:
        icon, grad, eyec = CAT[cat]
        brand = cat in ('home', 'hub', 'info')
        spec.update(variant='brand' if brand else 'light', icon=icon, tileGrad=list(grad), eyebrowColor=eyec,
                    chips=list(CHIPS['brand' if brand else 'scheme' if cat == 'schemes' else 'calc'][li]), maxTitle=80 if cat != 'home' else 72,
                    minTitle=44)
    return spec


# ---------------------------------------------------------------- colour helpers
def _lum(hx):
    hx = hx.lstrip('#')
    r, g, b = (int(hx[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def ensure_contrast(hx, fg='#ffffff', target=4.6):
    """Darken a background colour until white text on it reaches the target contrast."""
    hx = hx.lower()
    r, g, b = (int(hx.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
    k = 1.0
    while contrast('#%02x%02x%02x' % (int(r * k), int(g * k), int(b * k)), fg) < target and k > 0.2:
        k -= 0.03
    return '#%02x%02x%02x' % (int(r * k), int(g * k), int(b * k))


# ---------------------------------------------------------------- meta tags
def meta_block(p, img_url, indent):
    m = p['metas']
    L = p['lang']
    og_title = m.get('og:title') or p['title_raw']
    og_desc = m.get('og:description') or m.get('description') or m.get('twitter:description') or og_title
    og_type = 'article' if m.get('og:type', '').strip() == 'article' else 'website'
    url = p['canonical'] or (SITE + '/' + ('' if L == 'en' else L + '/') + ('' if p['slug'] == 'index' else p['slug']))
    alt = strip_brand(og_title)
    if 'nivesguru' not in alt.lower():
        alt += ALT_SUFFIX
    alt = alt.replace('"', '&quot;')
    rows = [('property', 'og:type', og_type), ('property', 'og:site_name', 'Nivesguru'),
            ('property', 'og:locale', LOCALE[L])]
    for o in LANGS:
        if o != L and o in p['hreflangs']:
            rows.append(('property', 'og:locale:alternate', LOCALE[o]))
    rows += [('property', 'og:url', url), ('property', 'og:title', og_title), ('property', 'og:description', og_desc),
             ('property', 'og:image', img_url), ('property', 'og:image:secure_url', img_url),
             ('property', 'og:image:type', 'image/jpeg'), ('property', 'og:image:width', '1200'),
             ('property', 'og:image:height', '630'), ('property', 'og:image:alt', alt),
             ('name', 'twitter:card', 'summary_large_image'), ('name', 'twitter:site', '@Nivesguru'),
             ('name', 'twitter:title', og_title), ('name', 'twitter:description', og_desc),
             ('name', 'twitter:image', img_url), ('name', 'twitter:image:alt', alt)]
    lines = [f'{indent}<!-- Share preview: tools/page-generator/og_images.py -->']
    lines += [f'{indent}<meta {k}="{n}" content="{v}">' for k, n, v in rows]
    return '\n'.join(lines) + '\n'


def rewrite_head(p, img_url):
    raw, end = p['raw'], p['head_end']
    head, rest = raw[:end], raw[end:]
    MARK = '\x00NG-OG\x00'
    state = {'indent': None}

    def repl(m):
        a = attrs(m.group(0))
        key = (a.get('property') or a.get('name') or '').lower()
        if not key.startswith(('og:', 'twitter:')):
            return m.group(0)
        if state['indent'] is None:
            state['indent'] = re.match(r'[ \t]*', m.group(0)).group(0) or '    '
            return MARK
        return ''
    head = OLD_COMMENT_RE.sub('', META_RE.sub(repl, head))
    if state['indent'] is None:                       # no share tags yet: put them after the description
        d = re.search(r'[ \t]*<meta\b(?:[^>"]|"[^"]*")*name="description"(?:[^>"]|"[^"]*")*>[ \t]*\n?', head)
        state['indent'] = (re.match(r'[ \t]*', d.group(0)).group(0) if d else '') or '    '
        if d:
            head = head[:d.end()] + ('' if d.group(0).endswith('\n') else '\n') + MARK + head[d.end():]
        else:
            head = head.rstrip('\n') + '\n' + MARK
    block = meta_block(p, img_url, state['indent'])
    i = head.index(MARK)
    if i > 0 and head[i - 1] != '\n':
        block = '\n' + block
    return head.replace(MARK, block) + rest


# ---------------------------------------------------------------- main
def engine_hash():
    h = hashlib.sha256()
    for f in ENGINE + sorted(glob.glob(os.path.join(ROOT, 'tools', 'og', 'fonts', '*.woff2'))) + \
            [os.path.join(ROOT, 'assets', 'fonts', 'inter-var.woff2'), os.path.join(ROOT, 'icons-vector.svg')]:
        h.update(os.path.basename(f).encode()); h.update(open(f, 'rb').read())
    return h.hexdigest()


def to_jpeg(png, out):
    from PIL import Image
    im = Image.open(png).convert('RGB')
    assert im.size == (1200, 630), im.size
    tmp = out + '.tmp'
    for q, sub in ((86, 0), (85, 2), (80, 2), (74, 2)):
        im.save(tmp, 'JPEG', quality=q, optimize=True, progressive=True, subsampling=sub)
        if os.path.getsize(tmp) < 190_000:
            break
    os.replace(tmp, out)


def main(argv):
    force = '--force' in argv
    preview = argv[argv.index('--preview') + 1] if '--preview' in argv else None   # render to a folder, change nothing
    only = set(a for a in argv if '/' in a and not a.startswith('-') and a != preview)
    files = sorted(glob.glob(os.path.join(ROOT, '*.html'))) + \
        sorted(glob.glob(os.path.join(ROOT, 'hi', '*.html'))) + sorted(glob.glob(os.path.join(ROOT, 'bn', '*.html')))
    pages = []
    for f in files:
        if os.path.basename(f)[:-5] in SKIP:
            continue
        p = parse(f)
        if p:
            pages.append(p)

    eh = engine_hash()
    try:
        manifest = json.load(open(MANIFEST, encoding='utf-8'))
    except (OSError, ValueError):
        manifest = {}
    new_manifest, jobs, specs = {}, [], {}
    for p in pages:
        spec = build_spec(p)
        key = spec['key']
        hsh = hashlib.sha256((eh + json.dumps(spec, ensure_ascii=False, sort_keys=True)).encode()).hexdigest()
        out = os.path.join(OG_DIR, p['lang'], p['slug'] + '.jpg')
        new_manifest[key] = hsh
        specs[key] = (p, spec, hsh)
        if preview:
            if not only or key in only:
                jobs.append((key, os.path.join(preview, key.replace('/', '__') + '.jpg'), spec))
            continue
        if force or manifest.get(key) != hsh or not os.path.isfile(out):
            if not only or key in only:
                jobs.append((key, out, spec))
            elif key in manifest:
                new_manifest[key] = manifest[key]     # not rendered this run: keep the old state
            else:
                new_manifest.pop(key)

    failed = []
    if jobs:
        tmpdir = tempfile.mkdtemp(prefix='ng-og-')
        try:
            jf = os.path.join(tmpdir, 'jobs.json')
            json.dump([{'out': os.path.join(tmpdir, f'{i}.png'), 'spec': s} for i, (_, _, s) in enumerate(jobs)],
                      open(jf, 'w', encoding='utf-8'), ensure_ascii=False)
            r = subprocess.run(['node', ENGINE[1], jf], capture_output=True, text=True)
            results = [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
            if r.returncode not in (0, 3) or len(results) != len(jobs):
                sys.stderr.write(r.stderr)
                raise SystemExit(f'og_images: renderer failed (exit {r.returncode})')
            for (key, out, _), res in zip(jobs, results):
                if not res.get('ok'):
                    failed.append(key)
                    new_manifest.pop(key, None)              # re-try next run
                    continue
                os.makedirs(os.path.dirname(out), exist_ok=True)
                to_jpeg(res['out'], out)
        finally:
            shutil.rmtree(tmpdir, ignore_errors=True)

    if preview:
        print(f'og_images preview: {len(jobs) - len(failed)} rendered to {preview}' + (f'; FAILED: {failed}' if failed else ''))
        return
    # images of pages that no longer exist
    for key in set(manifest) - set(new_manifest):
        if key not in specs:
            lang, slug = key.split('/', 1)
            f = os.path.join(OG_DIR, lang, slug + '.jpg')
            if os.path.isfile(f):
                os.remove(f)

    changed = 0
    for key, (p, spec, hsh) in specs.items():
        img = f"{SITE}/res/og/{p['lang']}/{p['slug']}.jpg?v={hsh[:8]}"
        new = rewrite_head(p, img)
        if new != p['raw']:
            open(p['path'], 'w', encoding='utf-8').write(new)
            changed += 1

    body = json.dumps(dict(sorted(new_manifest.items())), indent=0, ensure_ascii=False) + '\n'
    old = open(MANIFEST, encoding='utf-8').read() if os.path.isfile(MANIFEST) else None
    if body != old:
        os.makedirs(OG_DIR, exist_ok=True)
        open(MANIFEST, 'w', encoding='utf-8').write(body)
    print(f'og_images: {len(pages)} pages, {len(jobs) - len(failed)} images rendered, {changed} pages updated'
          + (f', {len(failed)} FAILED to fit: {", ".join(failed)}' if failed else ''))
    if failed:
        raise SystemExit(1)


if __name__ == '__main__':
    main(sys.argv[1:])
