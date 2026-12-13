"""Page assembly for the rewritten Hindi/Bengali pages (calculators from regional/regional2, content per module)."""
import os, re
from base import REPO
import regional, regional2, regional3

# key: (slug, hindi name, bengali name)
REG = {
    'sip': ('systematic-investment-plan-sip-return-calculator', 'SIP कैलकुलेटर', 'SIP ক্যালকুলেটর'),
    'lumpsum': ('lumpsum-calculator-online', 'लमसम कैलकुलेटर', 'লামসাম ক্যালকুলেটর'),
    'swp': ('swp-calculator-online', 'SWP कैलकुलेटर', 'SWP ক্যালকুলেটর'),
    'emi': ('emi-calculator-online', 'EMI कैलकुलेटर', 'EMI ক্যালকুলেটর'),
    'ci': ('compound-interest-calculator', 'चक्रवृद्धि ब्याज कैलकुलेटर', 'চক্রবৃদ্ধি সুদ ক্যালকুলেটর'),
    'si': ('simple-interest-calculator', 'साधारण ब्याज कैलकुलेटर', 'সরল সুদ ক্যালকুলেটর'),
    'inflation': ('inflation-calculator-india', 'महँगाई कैलकुलेटर', 'মূল্যবৃদ্ধি ক্যালকুলেটর'),
    'nps': ('national-pension-system-nps-calculator', 'NPS कैलकुलेटर', 'NPS ক্যালকুলেটর'),
    'apy': ('apy-calculator', 'अटल पेंशन योजना कैलकुलेटर', 'অটল পেনশন যোজনা ক্যালকুলেটর'),
    'kvp': ('kvp-calculator', 'किसान विकास पत्र कैलकुलेटर', 'কিষাণ বিকাশ পত্র ক্যালকুলেটর'),
    'nsc': ('national-savings-certificate-nsc-calculator', 'NSC कैलकुलेटर', 'NSC ক্যালকুলেটর'),
    'sgb': ('sgb-calculator', 'सॉवरेन गोल्ड बॉन्ड कैलकुलेटर', 'সভরেন গোল্ড বন্ড ক্যালকুলেটর'),
    'mssc': ('mahila-samman-savings-certificate-mssc-calculator', 'महिला सम्मान बचत पत्र कैलकुलेटर', 'মহিলা সম্মান সঞ্চয় পত্র ক্যালকুলেটর'),
    'td': ('post-office-time-deposit-td-calculator', 'पोस्ट ऑफ़िस TD कैलकुलेटर', 'পোস্ট অফিস TD ক্যালকুলেটর'),
    'pmjjby': ('pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator', 'PMJJBY कैलकुलेटर', 'PMJJBY ক্যালকুলেটর'),
    'pmsby': ('pradhan-mantri-suraksha-bima-yojana-pmsby-calculator', 'PMSBY कैलकुलेटर', 'PMSBY ক্যালকুলেটর'),
    'sb': ('sb-calculator', 'बचत खाता ब्याज कैलकुलेटर', 'সেভিংস অ্যাকাউন্ট সুদ ক্যালকুলেটর'),
    'ppf': ('ppf-calculator', 'PPF कैलकुलेटर', 'PPF ক্যালকুলেটর'),
    'ssy': ('sukanya-samriddhi-yojana-ssy-calculator', 'सुकन्या समृद्धि कैलकुलेटर', 'সুকন্যা সমৃদ্ধি ক্যালকুলেটর'),
    'fd': ('fixed-deposit-fd-calculator', 'FD कैलकुलेटर', 'FD ক্যালকুলেটর'),
    'rd': ('rd-calculator', 'RD कैलकुलेटर', 'RD ক্যালকুলেটর'),
    'mis': ('post-office-monthly-income-scheme-mis-calculator', 'पोस्ट ऑफ़िस MIS कैलकुलेटर', 'পোস্ট অফিস MIS ক্যালকুলেটর'),
    'scss': ('senior-citizens-savings-scheme-scss-calculator', 'SCSS कैलकुलेटर', 'SCSS ক্যালকুলেটর'),
    'tax': ('income-tax-calculator', 'इनकम टैक्स कैलकुलेटर', None),
    '80c': ('80c-tax-saving-calculator', '80C टैक्स बचत प्लानर', None),
    'salary': ('salary-calculator', 'सैलरी (इन-हैंड) कैलकुलेटर', 'স্যালারি (ইন-হ্যান্ড) ক্যালকুলেটর'),
    'hra': ('hra-calculator', 'HRA छूट कैलकुलेटर', 'HRA ছাড় ক্যালকুলেটর'),
    'epf': ('epf-calculator', 'EPF (PF) कैलकुलेटर', 'EPF (PF) ক্যালকুলেটর'),
    'gratuity': ('gratuity-calculator', 'ग्रेच्युटी कैलकुलेटर', 'গ্র্যাচুইটি ক্যালকুলেটর'),
    'homeloan': ('home-loan-emi-calculator', 'होम लोन EMI कैलकुलेटर', 'হোম লোন EMI ক্যালকুলেটর'),
    'retirement': ('retirement-calculator', 'रिटायरमेंट कैलकुलेटर', 'অবসর পরিকল্পনা ক্যালকুলেটর'),
    'stepup': ('step-up-sip-calculator', 'स्टेप-अप SIP कैलकुलेटर', 'স্টেপ-আপ SIP ক্যালকুলেটর'),
    'gst': ('gst-calculator', 'GST कैलकुलेटर', 'GST ক্যালকুলেটর'),
    'tds': ('tds-calculator', 'TDS कैलकुलेटर', 'TDS ক্যালকুলেটর'),
    'cg': ('capital-gain-tax-calculator', 'कैपिटल गेन टैक्स कैलकुलेटर', 'ক্যাপিটাল গেন ট্যাক্স ক্যালকুলেটর'),
    'cagr': ('cagr-calculator', 'CAGR कैलकुलेटर', 'CAGR ক্যালকুলেটর'),
}
R3 = ('salary', 'hra', 'epf', 'gratuity', 'homeloan', 'retirement', 'stepup', 'gst', 'tds', 'cg', 'cagr')
BANKS = {
    'sbi': ('SBI', 'SBI'), 'pnb': ('PNB', 'PNB'), 'bob': ('बैंक ऑफ़ बड़ौदा', 'ব্যাংক অফ বরোদা'),
    'boi': ('बैंक ऑफ़ इंडिया', 'ব্যাংক অফ ইন্ডিয়া'), 'ubi': ('यूनियन बैंक', 'ইউনিয়ন ব্যাংক'),
}
for b, (hn, bn) in BANKS.items():
    REG[f'{b}-fd'] = (f'{b}-fd-calculator', f'{hn} FD कैलकुलेटर', f'{bn} FD ক্যালকুলেটর')
    REG[f'{b}-rd'] = (f'{b}-rd-calculator', f'{hn} RD कैलकुलेटर', f'{bn} RD ক্যালকুলেটর')
    REG[f'{b}-sb'] = (f'{b}-sb-calculator', f'{hn} बचत खाता कैलकुलेटर', f'{bn} সেভিংস অ্যাকাউন্ট ক্যালকুলেটর')


def name(key, lang):
    return REG[key][1 if lang == 'hi' else 2]


def related(keys, lang):
    head = 'ये कैलकुलेटर भी काम आएँगे' if lang == 'hi' else 'এই ক্যালকুলেটরগুলোও কাজে লাগবে'
    chips = ''.join(f'<a class="ng-chip" href="/{lang}/{REG[k][0]}">{name(k, lang)}</a>' for k in keys if name(k, lang))
    hub = 'फ़ैमिली मनी हब' if lang == 'hi' else 'ফ্যামিলি মানি হাব'
    return f'''                    <h2>{head}</h2>
                    <div class="d-flex flex-wrap gap-2">{chips}<a class="ng-chip" href="/money-hub">{hub}</a></div>
'''


def legacy(lang, slug):
    """Keep the original publish date and share image of the page being replaced."""
    path = os.path.join(REPO, lang, slug + '.html')
    out = {}
    if os.path.exists(path):
        h = open(path, encoding='utf-8').read()
        m = re.search(r'"datePublished":\s*"([^"]+)"', h)
        if m: out['published'] = m.group(1)
        m = re.search(r'<meta property="og:image" content="([^"]+)"', h)
        if m: out['image'] = m.group(1).replace('/res/meta/res/meta/', '/res/meta/')
    return out


def alternates(slug):
    return [a for a in ('en', 'hi', 'bn') if os.path.exists(os.path.join(REPO, ('' if a == 'en' else a + '/') + slug + '.html'))]


def make(key, lang, calc=None, content='', faqs=(), rel=(), picks=None, opt=None, **kw):
    slug = REG[key][0]
    calc = calc or key.split('-')[-1]
    opt = opt or {}
    if calc in R3:
        form, result, script = regional3.build(calc, lang, picks, **opt)
    elif calc in ('fd', 'rd'):
        form, result, script = regional.build(calc, lang, picks, rate_default=opt.get('rate'), help=opt.get('help'))
    else:
        form, result, script = regional2.build(calc, lang, picks, **opt)
    d = dict(lang=lang, slug=slug, alternates=alternates(slug), form=form, result=result, script=script,
             app_name=name(key, lang), crumb=name(key, lang), faqs=list(faqs))
    d.update(legacy(lang, slug))
    d.update(kw)
    d['content'] = content + (related(rel, lang) if rel else '')
    return d
