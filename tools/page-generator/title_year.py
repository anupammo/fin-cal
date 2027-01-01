"""Page-title year on every en/hi/bn calculator page (January 2027: "… Calculator 2026" -> "… Calculator 2027").

The generators (p_bankfd.py, p_hubs.py, seo_snippets.py, rc_bank.py …) already write the new year. This step keeps the
older hand-maintained pages in line, so a title, its share tags, the h1 and the JSON-LD name/headline never disagree,
and the same page carries the year in all three languages. Runs in build_taxseason.sh before hreflang_sync.py and
og_images.py (which keeps og:title and re-renders the share image). Safe to re-run.

Only a page-title year changes: a bare OLD right after "Calculator(s)" / "कैलकुलेटर" / "ক্যালকুলেটর" / "Interest" /
"Prepayment" / "India", or "(OLD)" in a title. Left alone: "FY 2026-27", "AY 2027-28", "2026–27", dates ("16 Dec 2026",
"October–December 2026", "Last checked …"), "Budget 2026", "(New 2026 Rates)", meta descriptions, body text and the
wish pages (they have their own year system).
"""
import glob, html, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD, NEW = '2026', '2027'
WORD = r'(?:Calculators?|कैलकुलेटर|ক্যালকুলেটর|Interest|Prepayment|India)'
YEAR = re.compile(r'(%s \(?|\()%s(?![\d\-–/])' % (WORD, OLD))
# Pages whose title had no year while the same page in another language did (title text as it is in the page).
ADD = {
    'step-up-sip-calculator.html': ('Step-Up SIP Calculator:', f'Step-Up SIP Calculator {NEW}:'),
    'emi-calculator-online.html': ('EMI Calculator Online:', f'EMI Calculator Online {NEW}:'),
    'systematic-investment-plan-sip-return-calculator.html': ('SIP Return Calculator:', f'SIP Return Calculator {NEW}:'),
    'national-pension-system-nps-calculator.html': ('NPS Calculator by Nivesguru', f'NPS Calculator {NEW} by Nivesguru'),
    'national-savings-certificate-nsc-calculator.html': ('NSC Calculator by Nivesguru', f'NSC Calculator {NEW} by Nivesguru'),
    'sukanya-samriddhi-yojana-ssy-calculator.html': ('SSY Calculator:', f'SSY Calculator {NEW}:'),
    'ppf-calculator.html': ('PPF Calculator :', f'PPF Calculator {NEW} :'),
    # the Hindi and Bengali pages give the financial year here ("TDS कैलकुलेटर 2026-27")
    'tds-calculator.html': ('TDS Calculators:', 'TDS Calculators 2026-27:'),
    'capital-gain-tax-calculator.html': ('Capital Gain Tax Calculator:', 'Capital Gain Tax Calculator 2026-27:'),
    'salary-calculator.html': (f'In-Hand Salary Calculator {NEW}:', 'In-Hand Salary Calculator 2026-27:'),
    'hi/apy-calculator.html': ('अटल पेंशन योजना कैलकुलेटर:', f'अटल पेंशन योजना कैलकुलेटर {NEW}:'),
    'bn/apy-calculator.html': ('অটল পেনশন যোজনা ক্যালকুলেটর:', f'অটল পেনশন যোজনা ক্যালকুলেটর {NEW}:'),
}
for b in ('sbi', 'pnb', 'bob', 'boi', 'ubi'):
    ADD[f'hi/{b}-sb-calculator.html'] = ('बचत खाता ब्याज कैलकुलेटर:', f'बचत खाता ब्याज कैलकुलेटर {NEW}:')
    ADD[f'bn/{b}-sb-calculator.html'] = ('সেভিংস অ্যাকাউন্ট সুদ ক্যালকুলেটর:', f'সেভিংস অ্যাকাউন্ট সুদ ক্যালকুলেটর {NEW}:')
META_KEYS = ('title', 'og:title', 'twitter:title', 'og:image:alt', 'twitter:image:alt')


def roll(s, f):
    s = YEAR.sub(lambda m: m.group(1) + NEW, s)
    if f in ADD:
        a, b = ADD[f]
        for x, y in ((a, b), (html.escape(a, quote=False), html.escape(b, quote=False))):
            s = s.replace(x, y)
    return s


def meta(m, f):
    tag = m.group(0)
    k = re.search(r'\b(?:name|property)="([^"]+)"', tag)
    if not k or k.group(1) not in META_KEYS:
        return tag
    return re.sub(r'(\bcontent=")([^"]*)(")', lambda c: c.group(1) + roll(c.group(2), f) + c.group(3), tag, count=1)


n = []
for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    if f.endswith('wishes.html'):
        continue
    h = open(f, encoding='utf-8', newline='').read()
    if 'id="ng-wish-cfg"' in h or re.search(r'http-equiv=["\']refresh', h, re.I):
        continue
    o = h
    h = re.sub(r'(<title>)(.*?)(</title>)', lambda m: m.group(1) + roll(m.group(2), f) + m.group(3), h, count=1, flags=re.S)
    h = re.sub(r'<meta\b[^>]*>', lambda m: meta(m, f), h)
    h = re.sub(r'(<h1\b[^>]*>)(.*?)(</h1>)', lambda m: m.group(1) + YEAR.sub(lambda y: y.group(1) + NEW, m.group(2)) + m.group(3),
               h, count=1, flags=re.S)
    # JSON-LD page/breadcrumb names and headlines (FAQ questions such as "Did Budget 2026 …" do not match YEAR)
    h = re.sub(r'("(?:name|headline)"\s*:\s*")([^"]*)(")', lambda m: m.group(1) + roll(m.group(2), f) + m.group(3), h)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h)
        n.append(f)
print(f'title_year: {len(n)} pages changed')
