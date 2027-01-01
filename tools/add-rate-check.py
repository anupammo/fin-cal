"""Show the current government rate, the date it was last checked and the official source
right under the heading of every small-savings calculator, in English, Hindi and Bengali.

Each quarter: update QUARTER, CHECKED, NEXT and RATES below, then rerun. The script replaces
the old line, so it is safe to run as often as you like. Run from anywhere.
"""
import os, re

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

SOURCE = 'https://www.nsiindia.gov.in/'
QUARTER = {'en': 'October–December 2026', 'hi': 'अक्टूबर–दिसंबर 2026', 'bn': 'অক্টোবর–ডিসেম্বর 2026'}
CHECKED = {'en': '13 December 2026', 'hi': '13 दिसंबर 2026', 'bn': '13 ডিসেম্বর 2026'}
NEXT = {'en': '1 January 2027', 'hi': '1 जनवरी 2027', 'bn': '1 জানুয়ারি 2027'}

# page slug -> rate text per language
RATES = {
    'ppf-calculator': {'en': '7.1% a year', 'hi': '7.1% सालाना', 'bn': 'বছরে 7.1%'},
    'sukanya-samriddhi-yojana-ssy-calculator': {'en': '8.2% a year', 'hi': '8.2% सालाना', 'bn': 'বছরে 8.2%'},
    'national-savings-certificate-nsc-calculator': {'en': '7.7% a year, compounded yearly', 'hi': '7.7% सालाना, हर साल चक्रवृद्धि', 'bn': 'বছরে 7.7%, প্রতি বছর চক্রবৃদ্ধি'},
    'kvp-calculator': {'en': '7.5% a year (money doubles in 115 months)', 'hi': '7.5% सालाना (पैसा 115 महीने में दोगुना)', 'bn': 'বছরে 7.5% (টাকা 115 মাসে দ্বিগুণ)'},
    'senior-citizens-savings-scheme-scss-calculator': {'en': '8.2% a year, paid quarterly', 'hi': '8.2% सालाना, हर तिमाही भुगतान', 'bn': 'বছরে 8.2%, প্রতি ত্রৈমাসিকে প্রদান'},
    'scss-interest-rate-calculator': {'en': '8.2% a year, paid quarterly'},
    'post-office-monthly-income-scheme-mis-calculator': {'en': '7.4% a year, paid monthly', 'hi': '7.4% सालाना, हर महीने भुगतान', 'bn': 'বছরে 7.4%, প্রতি মাসে প্রদান'},
    'post-office-monthly-income-scheme-calculator': {'en': '7.4% a year, paid monthly'},
    'post-office-time-deposit-td-calculator': {'en': '6.9% (1 year), 7.0% (2 years), 7.1% (3 years), 7.5% (5 years)',
                                               'hi': '6.9% (1 साल), 7.0% (2 साल), 7.1% (3 साल), 7.5% (5 साल)',
                                               'bn': '6.9% (1 বছর), 7.0% (2 বছর), 7.1% (3 বছর), 7.5% (5 বছর)'},
    'post-office-rd-calculator': {'en': '6.7% a year (5-year RD)', 'hi': '6.7% सालाना (5 साल की RD)', 'bn': 'বছরে 6.7% (5 বছরের RD)'},
    'mahila-samman-savings-certificate-mssc-calculator': {'en': '7.5% a year on existing certificates (closed to new deposits since 31 March 2025)',
                                                         'hi': 'मौजूदा सर्टिफिकेट पर 7.5% सालाना (31 मार्च 2025 के बाद नया निवेश बंद)',
                                                         'bn': 'বিদ্যমান সার্টিফিকেটে বছরে 7.5% (31 মার্চ 2025-এর পর নতুন জমা বন্ধ)'},
}

TPL = {
    'en': 'Current rate: <b>{rate}</b> for {q}. Last checked {c} against the Ministry of Finance notification · '
          'Source: <a href="{src}" rel="noopener" target="_blank">National Savings Institute</a> · Next review {n}.',
    'hi': 'मौजूदा ब्याज दर: <b>{rate}</b> ({q} तिमाही)। वित्त मंत्रालय की अधिसूचना से {c} को जाँची गई · '
          'स्रोत: <a href="{src}" rel="noopener" target="_blank">नेशनल सेविंग्स इंस्टीट्यूट</a> · अगली समीक्षा {n}।',
    'bn': 'বর্তমান সুদের হার: <b>{rate}</b> ({q} ত্রৈমাসিক)। অর্থ মন্ত্রকের বিজ্ঞপ্তি মিলিয়ে {c} তারিখে যাচাই করা · '
          'সূত্র: <a href="{src}" rel="noopener" target="_blank">ন্যাশনাল সেভিংস ইনস্টিটিউট</a> · পরের পর্যালোচনা {n}।',
}

OLD = re.compile(r'\s*<p class="ng-ratecheck[^"]*"[^>]*>.*?</p>', re.S)
count = 0
for slug, rates in RATES.items():
    for lang, rate in rates.items():
        path = slug + '.html' if lang == 'en' else lang + '/' + slug + '.html'
        if not os.path.exists(path):
            continue
        html = open(path, encoding='utf-8').read()
        html = OLD.sub('', html)
        line = TPL[lang].format(rate=rate, q=QUARTER[lang], c=CHECKED[lang], n=NEXT[lang], src=SOURCE)
        tag = '\n<p class="ng-ratecheck small text-muted mb-3 mx-auto" style="max-width:48rem">' + line + '</p>'
        new, n = re.subn(r'(</h1>)', r'\1' + tag.replace('\\', '\\\\'), html, count=1)
        if n:
            open(path, 'w', encoding='utf-8').write(new)
            count += 1
print('rate line written on', count, 'page(s)')
