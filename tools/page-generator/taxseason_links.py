"""Tax-saving season block (January–March 2027) on the tax-saving pages in English, Hindi and Bengali.

A compact box right after the calculator: "Saving tax for FY 2026-27? Invest by 31 March 2027", a one-line
old-regime caveat (80C, 80D and 80CCD(1B) count only in the old regime) and 4–6 links to the other tax-saving
pages, chosen per page (never the page itself, only pages that exist in that language).

Date-aware at build time: on or before END the block is (re)written between <!-- taxseason-links --> markers;
after END every block is removed. Set TAXSEASON_TODAY=YYYY-MM-DD to test another day.
Runs in build_taxseason.sh after the generators and link steps. Safe to re-run: a second run changes nothing.
"""
import datetime, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

END = datetime.date(2027, 3, 31)   # last day to invest for FY 2026-27 old-regime deductions
TODAY = datetime.date.fromisoformat(os.environ['TAXSEASON_TODAY']) if os.environ.get('TAXSEASON_TODAY') else datetime.date.today()

SLUG = {
    '80c': '80c-tax-saving-calculator', 'reg': 'old-vs-new-tax-regime-calculator', 'itc': 'income-tax-calculator',
    'ppf': 'ppf-calculator', 'sip': 'systematic-investment-plan-sip-return-calculator', 'ssip': 'step-up-sip-calculator',
    'nps': 'national-pension-system-nps-calculator', 'npe': 'nps-vs-ppf-vs-epf-calculator',
    'ssy': 'sukanya-samriddhi-yojana-ssy-calculator', 'nsc': 'national-savings-certificate-nsc-calculator',
    'td': 'post-office-time-deposit-td-calculator', 'scss': 'senior-citizens-savings-scheme-scss-calculator',
    'fd': 'fixed-deposit-fd-calculator', 'pmj': 'pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator',
    'epf': 'epf-calculator', 'hra': 'hra-calculator', 'rent': 'rent-receipt-generator', 'adv': 'advance-tax-calculator',
    'sal': 'salary-calculator', 'hub': 'tax-calculators', 'd80': 'health-insurance-80d-calculator',
    'elss': 'elss-calculator',
}
# Link labels. ELSS (80C) links go to the ELSS calculator; the plain SIP calculator is linked only from the ELSS page.
LAB = {
    'en': {'80c': '80C tax-saving planner', 'reg': 'Old vs new regime (break-even)', 'itc': 'Income tax calculator',
           'ppf': 'PPF calculator', 'sip': 'SIP calculator', 'ssip': 'Step-up SIP', 'nps': 'NPS – 80CCD(1B)',
           'npe': 'NPS vs PPF vs EPF', 'ssy': 'Sukanya Samriddhi (SSY)', 'nsc': 'NSC calculator',
           'td': 'Post Office 5-year TD', 'scss': 'SCSS (60+)', 'fd': 'Tax-saver FD', 'pmj': 'PMJJBY life cover',
           'epf': 'EPF / VPF', 'hra': 'HRA exemption', 'rent': 'Rent receipt generator', 'adv': 'Advance tax',
           'sal': 'In-hand salary', 'hub': 'All tax calculators', 'd80': '80D health insurance', 'elss': 'ELSS calculator (80C)'},
    'hi': {'80c': '80C टैक्स बचत प्लानर', 'reg': 'पुरानी बनाम नई कर व्यवस्था', 'itc': 'इनकम टैक्स कैलकुलेटर',
           'ppf': 'PPF कैलकुलेटर', 'sip': 'SIP कैलकुलेटर', 'ssip': 'स्टेप-अप SIP', 'nps': 'NPS – 80CCD(1B)',
           'npe': 'NPS बनाम PPF बनाम EPF', 'ssy': 'सुकन्या समृद्धि (SSY)', 'nsc': 'NSC कैलकुलेटर',
           'td': 'पोस्ट ऑफ़िस 5 साल का TD', 'scss': 'SCSS (60+)', 'fd': 'टैक्स-सेवर FD', 'pmj': 'PMJJBY जीवन बीमा',
           'epf': 'EPF / VPF', 'hra': 'HRA छूट', 'rent': 'किराया रसीद जनरेटर', 'adv': 'एडवांस टैक्स',
           'sal': 'इन-हैंड सैलरी', 'hub': 'सभी टैक्स कैलकुलेटर', 'd80': '80D हेल्थ इंश्योरेंस', 'elss': 'ELSS कैलकुलेटर (80C)'},
    'bn': {'80c': '80C কর সাশ্রয় প্ল্যানার', 'reg': 'পুরনো বনাম নতুন কর ব্যবস্থা', 'itc': 'আয়কর ক্যালকুলেটর',
           'ppf': 'PPF ক্যালকুলেটর', 'sip': 'SIP ক্যালকুলেটর', 'ssip': 'স্টেপ-আপ SIP', 'nps': 'NPS – 80CCD(1B)',
           'npe': 'NPS বনাম PPF বনাম EPF', 'ssy': 'সুকন্যা সমৃদ্ধি (SSY)', 'nsc': 'NSC ক্যালকুলেটর',
           'td': 'পোস্ট অফিস 5 বছরের TD', 'scss': 'SCSS (60+)', 'fd': 'ট্যাক্স-সেভার FD', 'pmj': 'PMJJBY জীবন বিমা',
           'epf': 'EPF / VPF', 'hra': 'HRA ছাড়', 'rent': 'ভাড়ার রসিদ জেনারেটর', 'adv': 'অ্যাডভান্স ট্যাক্স',
           'sal': 'ইন-হ্যান্ড স্যালারি', 'hub': 'সব কর ক্যালকুলেটর', 'd80': '80D স্বাস্থ্য বিমা', 'elss': 'ELSS ক্যালকুলেটর (80C)'},
}
TEXT = {
    'en': ('Saving tax for FY 2026-27? Invest by 31 March 2027',
           '80C (up to ₹1.5 lakh), 80D and NPS 80CCD(1B) (an extra ₹50,000) count only in the old tax regime. '
           'Compare both regimes before you invest for tax.',
           'Tax-saving calculators'),
    'hi': ('FY 2026-27 में टैक्स बचाना है? 31 मार्च 2027 तक निवेश करें',
           '80C (₹1.5 लाख तक), 80D और NPS की 80CCD(1B) (ऊपर से ₹50,000) की छूट सिर्फ़ पुरानी कर व्यवस्था में मिलती है। '
           'टैक्स के लिए निवेश करने से पहले दोनों व्यवस्थाओं की तुलना कर लें।',
           'टैक्स बचत के कैलकुलेटर'),
    'bn': ('FY 2026-27-এ কর বাঁচাতে চান? 31 মার্চ 2027-এর মধ্যে বিনিয়োগ করুন',
           '80C (₹1.5 লাখ পর্যন্ত), 80D আর NPS-এর 80CCD(1B) (বাড়তি ₹50,000) ছাড় শুধু পুরনো কর ব্যবস্থায় মেলে। '
           'করের জন্য বিনিয়োগের আগে দুটো ব্যবস্থা মিলিয়ে দেখুন।',
           'কর সাশ্রয়ের ক্যালকুলেটর'),
}
# Page -> links, most relevant first. The 80C planner and the regime comparison come first everywhere else.
PICK = {
    '80c': ['reg', 'itc', 'elss', 'd80', 'ppf', 'nps'],
    'reg': ['80c', 'itc', 'd80', 'hra', 'nps', 'hub'],
    'itc': ['80c', 'reg', 'd80', 'hra', 'nps', 'hub'],
    'ppf': ['80c', 'reg', 'nsc', 'ssy', 'nps', 'itc'],
    'sip': ['80c', 'elss', 'reg', 'ppf', 'nps', 'itc'],
    'ssip': ['80c', 'reg', 'elss', 'ppf', 'nps'],
    'nps': ['80c', 'reg', 'npe', 'ppf', 'itc'],
    'npe': ['80c', 'reg', 'nps', 'ppf', 'itc'],
    'ssy': ['80c', 'reg', 'ppf', 'nsc', 'itc'],
    'nsc': ['80c', 'reg', 'td', 'ppf', 'ssy', 'elss'],
    'td': ['80c', 'reg', 'nsc', 'ppf', 'scss'],
    'scss': ['80c', 'reg', 'td', 'nsc', 'itc'],
    'fd': ['80c', 'reg', 'td', 'nsc', 'elss', 'itc'],
    'pmj': ['80c', 'reg', 'd80', 'itc', 'nps', 'ppf'],
    'epf': ['80c', 'reg', 'ppf', 'nps', 'npe'],
    'hra': ['80c', 'reg', 'itc', 'rent', 'sal'],
    'adv': ['80c', 'reg', 'itc', 'hub'],
    'sal': ['80c', 'reg', 'itc', 'hra', 'nps'],
    'hub': ['80c', 'reg', 'elss', 'd80', 'ppf', 'nps'],
    'd80': ['80c', 'reg', 'itc', 'elss', 'pmj', 'nps'],
    'elss': ['80c', 'reg', 'd80', 'sip', 'ppf', 'nsc'],
}
PREFIX = {'en': '', 'hi': 'hi/', 'bn': 'bn/'}
OPEN, CLOSE = '<!-- taxseason-links -->', '<!-- /taxseason-links -->'
BLOCK_RE = re.compile(r'\n?[ \t]*' + re.escape(OPEN) + r'.*?' + re.escape(CLOSE), re.S)
CALC_READY = '<span id="ng-calc-ready" hidden></span>'


def block(lang, key):
    head, note, aria = TEXT[lang]
    links = [k for k in PICK[key] if k != key and os.path.exists(PREFIX[lang] + SLUG[k] + '.html')][:6]
    chips = ''.join(f'\n                        <a class="ng-chip" href="/{PREFIX[lang]}{SLUG[k]}">{LAB[lang][k]}</a>' for k in links)
    return (f'\n    {OPEN}\n'
            f'    <section class="ng-taxseason my-3" aria-labelledby="ng-taxseason-h">\n'
            f'        <div class="container">\n'
            f'            <div class="row">\n'
            f'                <div class="col-12 col-lg-10 mx-auto" style="max-width: 860px">\n'
            f'                    <div class="card border-0 p-3" role="note">\n'
            f'                    <h2 class="h6 mb-1" id="ng-taxseason-h">{head}</h2>\n'
            f'                    <p class="small mb-2">{note}</p>\n'
            f'                    <nav class="d-flex flex-wrap gap-2" aria-label="{aria}">{chips}\n'
            f'                    </nav>\n'
            f'                    </div>\n'
            f'                </div>\n'
            f'            </div>\n'
            f'        </div>\n'
            f'    </section>\n'
            f'    {CLOSE}')


def apply(path, lang, key, show):
    h = open(path, encoding='utf-8', newline='').read(); o = h
    h = BLOCK_RE.sub('', h)
    if show:
        if CALC_READY in h:
            i = h.index(CALC_READY) + len(CALC_READY)
        elif h.count('</header>') == 1:
            i = h.index('</header>') + len('</header>')
        else:
            raise SystemExit(f'taxseason_links: no anchor in {path}')
        h = h[:i] + block(lang, key) + h[i:]
    if h != o:
        open(path, 'w', encoding='utf-8', newline='').write(h)
        return True
    return False


show = TODAY <= END
changed = [p for lang, pre in PREFIX.items() for key in PICK
           for p in [pre + SLUG[key] + '.html'] if os.path.exists(p) and apply(p, lang, key, show)]
print(f'taxseason-links: {"shown" if show else "removed (after " + END.isoformat() + ")"}, {len(changed)} page(s) changed')
for p in changed:
    print('  ' + p)
