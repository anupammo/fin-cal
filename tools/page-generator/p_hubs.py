"""Category hub pages in English, Hindi and Bengali: one page per topic listing every calculator on it.
Names come from each language's menu labels; the one-line summaries from each page's meta description.
The six topic hubs also get a 'How to choose' guide and three FAQs: English from hub_guides.py, Hindi and Bengali
from hub_guides_hibn.py (which links only /hi/ or /bn/ pages that exist, so build new hi/bn pages first).
This script writes the bare page; ./build_taxseason.sh runs it and then the theme/menu pipeline.

    cd tools/page-generator && NG_DATE=2026-12-22 python3 p_hubs.py
"""
import html, json, os, re
from base import page, esc
from hub_guides import GUIDES, guide_html, guide_faqs, set_modified
import hub_guides_hibn

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
ALL = ['en', 'hi', 'bn']
SITE = 'https://nivesguru.in/'


def L(lang, en, hi, bn):
    return {'en': en, 'hi': hi, 'bn': bn}[lang]


HUBS = [
    ('tax-calculators', ('Tax Calculators', 'टैक्स कैलकुलेटर', 'কর ক্যালকুলেটর'),
     ('Income tax, regime choice, advance tax, HRA, 80C, rent receipts, TDS, capital gains and GST for FY 2026-27.',
      'FY 2026-27 के लिए इनकम टैक्स, व्यवस्था का चुनाव, एडवांस टैक्स, HRA, 80C, किराया रसीद, TDS, कैपिटल गेन और GST।',
      'FY 2026-27-এর জন্য আয়কর, ব্যবস্থা বাছাই, অগ্রিম কর, HRA, 80C, ভাড়ার রসিদ, TDS, মূলধনী লাভ আর GST।'),
     ['income-tax-calculator', 'old-vs-new-tax-regime-calculator', 'advance-tax-calculator', 'hra-calculator', '80c-tax-saving-calculator', 'health-insurance-80d-calculator', 'elss-calculator',
      'rent-receipt-generator', 'tds-calculator', 'capital-gain-tax-calculator', 'gst-calculator', 'salary-calculator']),
    ('loan-emi-calculators', ('Loan & EMI Calculators', 'लोन और EMI कैलकुलेटर', 'ঋণ আর EMI ক্যালকুলেটর'),
     ('EMI, total interest and prepayment savings for home, car and personal loans.',
      'होम, कार और पर्सनल लोन की EMI, कुल ब्याज और प्रीपेमेंट से बचत।',
      'হোম, গাড়ি আর পার্সোনাল লোনের EMI, মোট সুদ আর আগাম শোধে সাশ্রয়।'),
     ['emi-calculator-online', 'home-loan-emi-calculator', 'car-loan-emi-calculator', 'personal-loan-emi-calculator', 'simple-interest-calculator', 'compound-interest-calculator']),
    ('bank-deposit-calculators', ('Bank FD, RD & Savings Calculators', 'बैंक FD, RD और बचत खाता कैलकुलेटर', 'ব্যাংক FD, RD আর সেভিংস ক্যালকুলেটর'),
     ('Fixed deposit, recurring deposit and savings account interest for SBI, PNB, Bank of Baroda, Bank of India, Union Bank, HDFC, ICICI, Axis, Kotak, Canara and IDBI.',
      'SBI, PNB, बैंक ऑफ़ बड़ौदा, बैंक ऑफ़ इंडिया, यूनियन बैंक, HDFC, ICICI, एक्सिस, कोटक, केनरा और IDBI की FD, RD और बचत खाते का ब्याज।',
      'SBI, PNB, ব্যাংক অফ বরোদা, ব্যাংক অফ ইন্ডিয়া, ইউনিয়ন ব্যাংক, HDFC, ICICI, অ্যাক্সিস, কোটাক, কানাড়া আর IDBI-র FD, RD আর সেভিংস অ্যাকাউন্টের সুদ।'),
     ['bank-fd-calculator', 'bank-rd-calculator', 'bank-savings-interest-calculator', 'fixed-deposit-fd-calculator', 'rd-calculator', 'sb-calculator', 'sbi-fd-calculator', 'pnb-fd-calculator', 'bob-fd-calculator', 'boi-fd-calculator', 'ubi-fd-calculator', 'sbi-rd-calculator', 'pnb-rd-calculator', 'bob-rd-calculator', 'boi-rd-calculator', 'ubi-rd-calculator', 'sbi-sb-calculator', 'pnb-sb-calculator', 'bob-sb-calculator', 'boi-sb-calculator', 'ubi-sb-calculator']),
    ('post-office-scheme-calculators', ('Post Office & Small Savings Calculators', 'पोस्ट ऑफ़िस और छोटी बचत योजना कैलकुलेटर', 'পোস্ট অফিস আর ক্ষুদ্র সঞ্চয় ক্যালকুলেটর'),
     ('Government-backed small savings schemes: PPF, Sukanya Samriddhi, NSC, KVP, MIS, time deposit, RD, SCSS and Mahila Samman.',
      'सरकारी गारंटी वाली छोटी बचत योजनाएँ: PPF, सुकन्या समृद्धि, NSC, KVP, MIS, टाइम डिपॉज़िट, RD, SCSS और महिला सम्मान।',
      'সরকারি নিশ্চয়তার ক্ষুদ্র সঞ্চয় প্রকল্প: PPF, সুকন্যা সমৃদ্ধি, NSC, KVP, MIS, টাইম ডিপোজিট, RD, SCSS আর মহিলা সম্মান।'),
     ['ppf-calculator', 'sukanya-samriddhi-yojana-ssy-calculator', 'national-savings-certificate-nsc-calculator', 'kvp-calculator',
      'post-office-monthly-income-scheme-mis-calculator', 'post-office-time-deposit-td-calculator', 'post-office-rd-calculator',
      'senior-citizens-savings-scheme-scss-calculator', 'mahila-samman-savings-certificate-mssc-calculator']),
    ('retirement-pension-calculators', ('Retirement & Pension Calculators', 'रिटायरमेंट और पेंशन कैलकुलेटर', 'অবসর আর পেনশন ক্যালকুলেটর'),
     ('Plan the retirement corpus and pension: NPS, EPF, PPF, Atal Pension Yojana, SCSS and gratuity.',
      'रिटायरमेंट फ़ंड और पेंशन की योजना: NPS, EPF, PPF, अटल पेंशन योजना, SCSS और ग्रेच्युटी।',
      'অবসরের তহবিল আর পেনশনের পরিকল্পনা: NPS, EPF, PPF, অটল পেনশন যোজনা, SCSS আর গ্র্যাচুইটি।'),
     ['retirement-calculator', 'national-pension-system-nps-calculator', 'nps-vs-ppf-vs-epf-calculator', 'epf-calculator', 'apy-calculator',
      'senior-citizens-savings-scheme-scss-calculator', 'gratuity-calculator', 'leave-encashment-calculator', 'swp-calculator-online']),
    ('salary-calculators', ('Salary & Allowance Calculators', 'सैलरी और भत्ता कैलकुलेटर', 'বেতন আর ভাতা ক্যালকুলেটর'),
     ('In-hand salary from CTC, DA and arrears, HRA exemption, EPF, gratuity and leave encashment.',
      'CTC से इन-हैंड सैलरी, DA और एरियर, HRA छूट, EPF, ग्रेच्युटी और लीव एनकैशमेंट।',
      'CTC থেকে হাতে-পাওয়া বেতন, DA আর এরিয়ার, HRA ছাড়, EPF, গ্র্যাচুইটি আর লিভ এনক্যাশমেন্ট।'),
     ['salary-calculator', 'da-calculator', 'hra-calculator', 'epf-calculator', 'gratuity-calculator', 'leave-encashment-calculator', 'income-tax-calculator']),
    ('sip-mutual-fund-calculators', ('SIP & Mutual Fund Calculators', 'SIP और म्यूचुअल फ़ंड कैलकुलेटर', 'SIP আর মিউচুয়াল ফান্ড ক্যালকুলেটর'),
     ('SIP, step-up SIP, goal-based SIP, lump sum, SWP, CAGR, XIRR and inflation.',
      'SIP, स्टेप-अप SIP, लक्ष्य के लिए SIP, एकमुश्त निवेश, SWP, CAGR, XIRR और महँगाई।',
      'SIP, স্টেপ-আপ SIP, লক্ষ্যভিত্তিক SIP, এককালীন বিনিয়োগ, SWP, CAGR, XIRR আর মুদ্রাস্ফীতি।'),
     ['systematic-investment-plan-sip-return-calculator', 'step-up-sip-calculator', 'elss-calculator', 'goal-sip-calculator', 'lumpsum-calculator-online', 'swp-calculator-online',
      'cagr-calculator', 'xirr-calculator', 'inflation-calculator-india', 'sovereign-gold-bond-calculator']),
]


NAMES = {('en', 'post-office-monthly-income-scheme-mis-calculator'): 'Post Office MIS Calculator',
         ('en', 'senior-citizens-savings-scheme-scss-calculator'): 'SCSS Calculator',
         ('en', 'mahila-samman-savings-certificate-mssc-calculator'): 'Mahila Samman (MSSC) Calculator',
         ('en', 'systematic-investment-plan-sip-return-calculator'): 'SIP Calculator',
         ('en', 'sovereign-gold-bond-calculator'): 'Sovereign Gold Bond (SGB) Calculator',
         ('en', 'post-office-time-deposit-td-calculator'): 'Post Office Time Deposit Calculator',
         ('en', 'tds-calculator'): 'TDS Calculator',
         ('hi', 'post-office-rd-calculator'): 'पोस्ट ऑफिस RD कैलकुलेटर', ('bn', 'post-office-rd-calculator'): 'পোস্ট অফিস RD ক্যালকুলেটর',
         ('en', 'elss-calculator'): 'ELSS Calculator', ('hi', 'elss-calculator'): 'ELSS कैलकुलेटर', ('bn', 'elss-calculator'): 'ELSS ক্যালকুলেটর'}


def menu_names(lang):
    f = os.path.join(REPO, 'index.html' if lang == 'en' else f'{lang}/index.html')
    h = open(f, encoding='utf-8').read()
    return {s: html.unescape(n).strip() for s, n in re.findall(r'class="dropdown-item" href="([a-z0-9-]+)">([^<]+)</a>', h)}


def summary(path):
    h = open(path, encoding='utf-8').read()
    m = re.search(r'name="description"\s+content="([^"]*)"', h)
    d = re.sub(r'\s+', ' ', html.unescape(m.group(1))).strip() if m else ''
    parts = re.split(r'(?<=[.।?!])\s', d)
    first = parts[0]
    if len(parts) > 1 and len(first) < 40:   # a very short first sentence takes the next one with it
        first += ' ' + parts[1]
    if len(first) > 190 and len(parts[0]) <= 190:
        first = parts[0]
    return first if len(first) <= 190 else clip(parts[0])


CONJ = re.compile(r'(?:\s+(?:and|or|&|और|या|আর|বা|ও|एवं|तथा))+$', re.I)


def clip(t, lo=90, hi=170):
    """Shorten one long sentence at the last clause boundary (', ', ' — ', ': ', '; ') between lo and hi characters,
    drop a trailing 'and/or' word and end with '…'; if there is no boundary, cut at the last word before hi."""
    cuts = [m.start() for m in re.finditer(r', | — | – |: |; ', t[:hi]) if m.start() >= lo]
    head = t[:cuts[-1]] if cuts else t[:hi].rsplit(' ', 1)[0]
    head = CONJ.sub('', head.rstrip(' ,;:—–-')).rstrip(' ,;:—–-')
    return head + '…'


def h1(path):
    h = open(path, encoding='utf-8').read()
    m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(1)))).strip() if m else ''
    return re.split(r' [–—:-] ', t)[0]


def hub_page(hub, lang, names):
    slug, title, intro, items = hub
    pre = '' if lang == 'en' else f'/{lang}/'
    cards, listed = [], []
    for s in items:
        path = os.path.join(REPO, (s if lang == 'en' else f'{lang}/{s}') + '.html')
        if not os.path.exists(path):
            continue
        n = re.sub(r'\s+', ' ', NAMES.get((lang, s)) or names.get(s) or h1(path)).strip()
        listed.append((s, n))
        cards.append(f'''                        <div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="{pre}{s}">
                            <div class="card-body"><h2 class="h6 mb-1">{esc(n)}</h2><p class="small text-body-secondary mb-0">{esc(summary(path))}</p></div></a></div>''')
    others = ' · '.join(f'<a href="{pre}{h[0]}">{h[1][ALL.index(lang)]}</a>' for h in HUBS if h[0] != slug)
    t = title[ALL.index(lang)]
    app = f'''                        <p class="lead fs-6 mb-4">{intro[ALL.index(lang)]}</p>
                        <div class="row g-3 mb-4">
{chr(10).join(cards)}
                        </div>'''
    if slug not in GUIDES:
        guide = ''
    else:
        guide = guide_html(slug) if lang == 'en' else hub_guides_hibn.guide_html(lang, slug)
    content = guide + f'''                    <h2>{L(lang, 'More calculator categories', 'और श्रेणियाँ', 'আরও বিভাগ')}</h2>
                    <p>{others} · <a href="{pre or '/'}money-hub">{L(lang, 'Family Money Hub', 'फ़ैमिली मनी हब', 'ফ্যামিলি মানি হাব')}</a></p>
'''
    faqs = [(L(lang, f'Are these {t.lower()} free?', f'क्या ये {t} मुफ़्त हैं?', f'এই {t} কি বিনামূল্যে?'),
             L(lang, 'Yes. Every calculator is free, needs no sign-up and runs in your browser; nothing you type is sent anywhere.',
               'हाँ। हर कैलकुलेटर मुफ़्त है, साइन-अप की ज़रूरत नहीं और आपके ब्राउज़र में ही चलता है; आप जो भरते हैं वह कहीं नहीं भेजा जाता।',
               'হ্যাঁ। প্রতিটা ক্যালকুলেটর বিনামূল্যে, সাইন-আপ লাগে না আর আপনার ব্রাউজারেই চলে; আপনি যা লেখেন তা কোথাও পাঠানো হয় না।'))]
    if guide:
        faqs += guide_faqs(slug) if lang == 'en' else hub_guides_hibn.guide_faqs(lang, slug)
    p = dict(lang=lang, alternates=ALL, slug=slug, image=SITE + 'res/meta/' + slug + '.png',
             title=L(lang, f'{t}: {len(listed)} Free Calculators (2027) | Nivesguru', f'{t}: {len(listed)} मुफ़्त कैलकुलेटर (2027) | Nivesguru', f'{t}: {len(listed)}টি বিনামূল্যের ক্যালকুলেটর (2027) | Nivesguru'),
             description=intro[ALL.index(lang)], app_name=t, h1=t, crumb=t,
             tagline=L(lang, f'{len(listed)} calculators · free · in English, Hindi and Bengali', f'{len(listed)} कैलकुलेटर · मुफ़्त · हिंदी, अंग्रेज़ी और बांग्ला में', f'{len(listed)}টি ক্যালকুলেটর · বিনামূল্যে · বাংলা, হিন্দি আর ইংরেজিতে'),
             basis=L(lang, 'Rules and rates for FY 2026-27', 'FY 2026-27 के नियम और दरें', 'FY 2026-27-এর নিয়ম আর হার'),
             form='', result='', script='', app_html=app, content=content, faqs=faqs)
    return p, listed


def fix_schema(lang, slug, t, listed):
    """Swap the generic WebApplication block for CollectionPage + ItemList, which describes a hub correctly."""
    f = os.path.join(REPO, (slug if lang == 'en' else f'{lang}/{slug}') + '.html')
    h = open(f, encoding='utf-8').read()
    pre = SITE + ('' if lang == 'en' else lang + '/')
    new = json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": t, "url": pre + slug,
                      "inLanguage": {'en': 'en-IN', 'hi': 'hi-IN', 'bn': 'bn-IN'}[lang],
                      "mainEntity": {"@type": "ItemList", "itemListElement": [
                          {"@type": "ListItem", "position": i + 1, "name": n, "url": pre + s} for i, (s, n) in enumerate(listed)]}},
                     ensure_ascii=False, indent=4)
    h2, k = re.subn(r'(<script type="application/ld\+json">\s*)\{\s*"@context": "https://schema.org",\s*"@type": "WebApplication".*?\n\s*\}(\s*</script>)',
                    lambda m: m.group(1) + new + m.group(2), h, count=1, flags=re.S)
    assert k == 1, f
    open(f, 'w', encoding='utf-8').write(h2)


if __name__ == '__main__':
    for lang in ALL:
        names = menu_names(lang)
        for hub in HUBS:
            p, listed = hub_page(hub, lang, names)
            page(p)
            fix_schema(lang, hub[0], p['h1'], listed)
            if hub[0] in GUIDES:
                if lang == 'en':
                    set_modified(os.path.join(REPO, hub[0] + '.html'))
                else:
                    hub_guides_hibn.set_modified(os.path.join(REPO, lang, hub[0] + '.html'), lang)
            print('built', lang, hub[0], len(listed))
