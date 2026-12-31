"""Deeper English savings and government-scheme pages: PPF, SSY, NSC, NPS, PMJJBY and PMSBY. All six are legacy static HTML.

Each page gets a worked table whose figures use the same method as the page's own calculator script (reproduced
below), a rules section, links to related calculators and new FAQs. The calculator scripts are replaced with fixed
versions (between /* savings-deep:js */ markers): the old ones swapped the pie-chart slices (PPF, SSY), ignored the
"years" slider (PPF), clamped the SSY minimum to ₹1,000, could not show NPS results when the starting age was 60 or
more, printed unformatted numbers and stacked a new chart on every click.

Rates come from each page's own "Current rate" line (PPF, SSY, NSC), so the tables move with them. NPS returns and
annuity rates are assumptions and are labelled as such. PMJJBY/PMSBY premiums and covers are the ones the pages state.

Idempotent: blocks sit between <!-- savings-deep:* --> markers and are replaced on every run; text fixes check first.
Ends by running tools/sync-faq-schema.py --fix on the six pages (their FAQPage JSON-LD follows the visible FAQ).
"""
import json, os, re, subprocess, sys
from datetime import date
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

PPF = 'ppf-calculator.html'
SSY = 'sukanya-samriddhi-yojana-ssy-calculator.html'
NSC = 'national-savings-certificate-nsc-calculator.html'
NPS = 'national-pension-system-nps-calculator.html'
JJ = 'pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator.html'
SB = 'pradhan-mantri-suraksha-bima-yojana-pmsby-calculator.html'
for f in (PPF, SSY, NSC, NPS, JJ, SB, '80c-tax-saving-calculator.html', 'nps-vs-ppf-vs-epf-calculator.html', 'epf-calculator.html',
          'retirement-calculator.html', 'apy-calculator.html', 'kvp-calculator.html', 'post-office-time-deposit-td-calculator.html',
          'senior-citizens-savings-scheme-scss-calculator.html', 'income-tax-calculator.html', 'old-vs-new-tax-regime-calculator.html',
          'goal-sip-calculator.html', 'post-office-scheme-calculators.html', 'mahila-samman-savings-certificate-mssc-calculator.html'):
    assert os.path.exists(f), f

DATE_ISO = '2026-12-31T10:00:00+05:30'
DATE_SHOW = ('2026-12-31', 'Dec 31, 2026')


def read(f):
    return open(f, encoding='utf-8').read()


def rate(f):
    return float(re.search(r'Current rate: <b>([\d.]+)%', read(f)).group(1))


def quarter(f):
    return re.search(r'Current rate: <b>[^<]*</b> for ([A-Z][a-z]+–[A-Z][a-z]+ \d{4})', read(f)).group(1)


def inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


def lakh(n):
    v = round(n / 100000, 2)
    return f'₹{v:g} lakh'


# ---------------------------------------------------------------- the calculators' own maths (same as the JS below)
def ppf(p, r, n):
    """Deposit p at the start of every year for n years, interest r% compounded yearly (PPF calculator)."""
    b = 0.0
    for _ in range(n):
        b = (b + p) * (1 + r / 100)
    return b


def ppf_years(p, r, n):
    rows, b = [], 0.0
    for y in range(1, n + 1):
        start = b + p
        b = start * (1 + r / 100)
        rows.append((y, p * y, start * r / 100, b))
    return rows


def ssy(p, r):
    """Deposit p at the start of each of the first 15 years; the balance earns r% a year until year 21 (SSY calculator)."""
    b = 0.0
    for y in range(21):
        b = (b + (p if y < 15 else 0)) * (1 + r / 100)
    return b


def ssy_years(p, r):
    out, b = {}, 0.0
    for y in range(1, 22):
        b = (b + (p if y <= 15 else 0)) * (1 + r / 100)
        out[y] = b
    return out


def nsc(p, r, n=5):
    return p * (1 + r / 100) ** n


def nps(p, r, n):
    return ppf(p, r, n)          # same yearly-deposit formula as the NPS calculator


# ---------------------------------------------------------------- helpers
def fix(s, old, new):
    """Replace a phrase in the page body (not the JSON-LD; sync-faq-schema rebuilds that), matching any run of
    whitespace between its words. Idempotent."""
    b = s.index('<body')
    head, body = s[:b], s[b:]
    pat = r'\s+'.join(re.escape(w) for w in old.split())
    assert not (new and re.search(pat, new)), ('replacement contains the old text', old[:70])
    body, n = re.subn(pat, lambda m: new, body)
    assert n or not new or new in body, ('not found', old[:70])
    return head + body


def put(s, tag, block, anchor):
    s = re.sub(rf'<!-- savings-deep:{tag} -->.*?<!-- /savings-deep:{tag} -->\n', '', s, flags=re.S)
    assert anchor in s, anchor
    return s.replace(anchor, block + anchor, 1)


def table(head, rows, hide=(), foot=None):
    def cell(i, v, tag):
        c = ' class="d-none d-sm-table-cell"' if i in hide else ''
        sc = ' scope="col"' if tag == 'th' and foot is None else ''
        return f'<{tag}{c}{sc}>{v}</{tag}>'
    h = ''.join(f'<th scope="col"{" class=\"d-none d-sm-table-cell\"" if i in hide else ""}>{v}</th>' for i, v in enumerate(head))
    b = ''
    for r in rows:
        b += '<tr>' + f'<th scope="row">{r[0]}</th>' + ''.join(
            f'<td{" class=\"d-none d-sm-table-cell\"" if i + 1 in hide else ""}>{v}</td>' for i, v in enumerate(r[1:])) + '</tr>'
    return (f'<div class="table-responsive"><table class="table table-sm lead fs-6 align-middle">'
            f'<thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>')


def ul(items):
    return '<ul class="lead fs-6">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def links(items):
    return ('<p class="lead fs-6 mb-0">Related calculators: ' + ' · '.join(f'<a href="/{u}">{t}</a>' for u, t in items) + '</p>')


def section(tag, sid, inner):
    return f'''<!-- savings-deep:{tag} -->
    <section class="my-5" id="{sid}">
        <div class="container">
            <div class="row">
                <div class="col-12">
                    <div class="card shadow border-0 my-3">
                        <div class="card-body px-4 px-md-5">
{inner}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
<!-- /savings-deep:{tag} -->
'''


def faq_block(qa):
    body = ''.join(f'                    <p>{q}</p>\n                    <p class="lead fs-6">{a}</p>\n' for q, a in qa)
    return (f'<!-- savings-deep:faq -->\n            <div class="row">\n                <div class="col-12">\n{body}'
            f'                </div>\n            </div>\n<!-- /savings-deep:faq -->\n')


def put_faq(s, qa):
    s = re.sub(r'<!-- savings-deep:faq -->.*?<!-- /savings-deep:faq -->\n', '', s, flags=re.S)
    m = re.search(r'<section id="faqs?">', s)
    end = s.index('    </section>', m.end())
    hr = s.find('            <div class="row">\n                <div class="col-12">\n                    <hr>', m.end(), end)
    at = hr if hr > 0 else s.rindex('        </div>\n', m.end(), end)
    return s[:at] + faq_block(qa) + s[at:]


JS_RE = re.compile(r'    <script>\n((?:(?!</script>).)*?)    </script>\n(?=    <script src="app\.js"></script>)', re.S)


def put_js(s, js, must):
    m = None
    for m in JS_RE.finditer(s):
        pass
    assert m and must in m.group(1), must
    return s[:m.start()] + '    <script>\n        /* savings-deep:js */\n' + js.strip('\n') + '\n        /* /savings-deep:js */\n    </script>\n' + s[m.end():]


def finish(s):
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{DATE_ISO}"', s, count=1)
    s = re.sub(r'<time (?:pubdate="pubdate" )?datetime="[\d-]+">Modified : [^<]*</time>',
               f'<time datetime="{DATE_SHOW[0]}">Modified : {DATE_SHOW[1]}</time>', s)
    return s


FMT_JS = '''        function ngInr(x) { return '\\u20b9' + Math.round(x).toLocaleString('en-IN'); }
        function ngSet(id, v) { document.getElementById(id).textContent = v; }
        // two-part .ng-bar (replaces the old Chart.js pie)
        function ngBar(a, b) {
            var t = a + b, w = t > 0 ? a / t * 100 : 50;
            document.getElementById("barA").style.width = w + "%";
            document.getElementById("barB").style.width = (100 - w) + "%";
        }
'''


# ---------------------------------------------------------------- modern calculator card (.ng-kpi / .ng-big / .ng-bar)
RESULT_RE = re.compile(r'<!-- savings-deep:result -->.*?<!-- /savings-deep:result -->'
                       r'|<div class="card-body[^"]*">\s*<div class="(?:p-5|px-5)">\s*<div class="card border-0">\s*<div class="card-body[^"]*">\s*'
                       r'<table id="myTbl"[^>]*></table>\s*</div>\s*</div>\s*(?:<canvas id="myChart"></canvas>\s*)?</div>\s*</div>', re.S)
IND = ' ' * 32


def kpi(label, kid, col='col-6'):
    return f'{IND}    <div class="{col}"><div class="ng-kpi"><small>{label}</small><b id="{kid}">–</b></div></div>\n'


def result_card(title, big_label, big_id, kpis, bar=None, note=''):
    """kpis: [(label, id[, col])]; bar: (label A, label B) for the two-part bar filled by ngBar()."""
    h = (f'<!-- savings-deep:result -->\n{IND[:-4]}<div class="card-body p-4 p-md-5" aria-live="polite">\n'
         f'{IND}<h2 class="h5 mb-3">{title}</h2>\n'
         f'{IND}<div class="ng-kpi mb-3"><small>{big_label}</small><span class="ng-big" id="{big_id}">–</span></div>\n'
         f'{IND}<div class="row g-2 mb-3">\n' + ''.join(kpi(*k) for k in kpis) + f'{IND}</div>\n')
    if bar:
        h += (f'{IND}<div class="ng-bar mb-1" aria-hidden="true"><span id="barA" style="background:var(--ng-chart-1)"></span>'
              f'<span id="barB" style="background:var(--ng-chart-3)"></span></div>\n'
              f'{IND}<div class="ng-legend small"><span style="background:var(--ng-chart-1)"></span>{bar[0]} &nbsp;'
              f'<span style="background:var(--ng-chart-3)"></span>{bar[1]}</div>\n')
    if note:
        h += f'{IND}{note}\n'
    return h + f'{IND[:-4]}</div>\n{IND[:-4]}<!-- /savings-deep:result -->'


CHART_JS = '    <script src="/assets/vendor/chart-2.5.0.min.js"></script>\n'


def modern_card(s, result, labels=()):
    """Swap the legacy result table + pie for KPI tiles and tidy the input card (same padding as the modern pages).
    labels: extra (old, new) replacements inside <header>. Idempotent."""
    s, n = RESULT_RE.subn(lambda m: result, s, count=1)
    assert n == 1, 'result card not found'
    s = s.replace(CHART_JS, '')
    a = s.index('<header'); b = s.index('</header>', a)
    h = s[a:b]
    h = re.sub(r'<div class="card-body">(\s*)<div class="(?:px-5 pt-5|p-5)">(\s*<nav aria-label="breadcrumb">)', r'<div class="card-body p-4 p-md-5">\1<div>\2', h, count=1)
    h = re.sub(r'<h1 class="([^"]*)">', lambda m: '<h1 class="' + ' '.join(c for c in m.group(1).replace('mb-5', 'mb-2').split() if c != 'px-5') + '">', h, count=1)
    h = re.sub(r'<form class="(?:px-5 lead fs-6|lead fs-6 px-5|px-5|pt-)">', '<form class="ng-calc" onsubmit="return false">', h, count=1)
    h = h.replace('<div class="card bg-pattern shadow h-100 border-0">', '<div class="card shadow h-100 border-0">')
    for old, new in labels:
        if old in h:
            h = h.replace(old, new, 1)
        else:
            assert new in h, ('label not found', old[:70])
    assert '<form class="ng-calc"' in h and 'card-body p-4 p-md-5' in h
    return s[:a] + h + s[b:]

# ==================================================================== PPF
R_PPF, Q_PPF = rate(PPF), quarter(PPF)
P_MAX = 150000
yr_rows = [(y, inr(dep), inr(intr), f'<b>{inr(bal)}</b>' if y == 15 else inr(bal)) for y, dep, intr, bal in ppf_years(P_MAX, R_PPF, 15)]
ext = [(n, inr(P_MAX * n), f'<b>{inr(ppf(P_MAX, R_PPF, n))}</b>', inr(ppf(P_MAX, R_PPF, n) - P_MAX * n)) for n in (15, 20, 25, 30)]
amt_rows = [(inr(p), inr(p / 12), inr(ppf(p, R_PPF, 15)), inr(ppf(p, R_PPF, 25))) for p in (12000, 24000, 50000, 100000, 150000)]

PPF_A = section('a', 'ppf-year-by-year', f'''                            <h2 class="h3 my-3">PPF year-by-year table: ₹1.5 lakh a year at {R_PPF:g}%</h2>
                            <p class="lead fs-6">How a PPF account grows if you deposit the maximum ₹1,50,000 at the start of every financial year, at the {Q_PPF} rate of {R_PPF:g}%. These are the figures the calculator above shows.</p>
''' + table(['Year', 'Deposited so far', 'Interest that year', 'Balance at year end'], yr_rows, hide=(2,)) + f'''
                            <p class="small text-muted">Each year's deposit is added on 1 April and the whole balance earns {R_PPF:g}% for the year, rounded to the rupee. In a real account interest is worked out every month on the lowest balance between the 5th and the end of the month and added once a year on 31 March, so deposit before the 5th (best, before 5 April) to match this table. The rate can change every quarter; your figures will change with it.</p>
                            <h3 class="h4 mt-4">Different yearly amounts</h3>
''' + table(['Yearly deposit', 'Per month', 'After 15 years', 'After 25 years'], amt_rows, hide=(1,)) + f'''
                            <h3 class="h4 mt-4">If you extend after 15 years (₹1.5 lakh a year, deposits continue)</h3>
''' + table(['Years', 'Total deposited', 'Balance', 'Interest earned'], ext, hide=(3,)) + f'''
                            <p class="small text-muted mb-0">Extensions are in blocks of 5 years. Set the "Years" slider in the calculator to 20, 25 or 30 to see your own amount. All of it is tax-free.</p>''')

PPF_B = section('b', 'ppf-rules', f'''                            <h2 class="h3 my-3">PPF rules in one place</h2>
''' + ul([
    '<b>Who can open:</b> any resident Indian, one account per person. A parent or guardian can open one for a minor. NRIs cannot open a new account.',
    '<b>Deposit:</b> at least ₹500 and at most ₹1,50,000 in a financial year, in multiples of ₹50. Pay in one go or in as many instalments as you like.',
    '<b>Term:</b> 15 full financial years after the year you open it. After that you can extend in blocks of 5 years, any number of times.',
    '<b>Missed a year:</b> if you deposit less than ₹500 in a year, the account becomes discontinued. To revive it, pay ₹500 for every missed year plus a ₹50 fee for each.',
    '<b>Loan:</b> from the 3rd to the 6th financial year, up to 25% of the balance at the end of the second year before the year you apply. The interest is 1% more than the PPF rate.',
    '<b>Partial withdrawal:</b> once a year from the 7th financial year (counting the year you open it as the first). You can take up to 50% of the balance at the end of the 4th year before, or of the previous year, whichever is lower.',
    '<b>Closing early:</b> allowed after 5 years only for serious illness, higher education or moving abroad, and 1% less interest is paid for the whole period.',
    '<b>At 15 years:</b> close it and take everything; let it run without new deposits (interest continues); or submit the extension form within one year of maturity and keep depositing for another 5 years.',
    '<b>Tax:</b> deposits count for Section 80C (up to ₹1.5 lakh together with EPF, ELSS, life insurance and others), but only in the old tax regime. Interest and the maturity amount are tax-free in both regimes.',
]) + links([('80c-tax-saving-calculator', '80C tax-saving planner'), ('nps-vs-ppf-vs-epf-calculator', 'NPS vs PPF vs EPF'),
            ('sukanya-samriddhi-yojana-ssy-calculator', 'SSY calculator'), ('national-savings-certificate-nsc-calculator', 'NSC calculator'),
            ('epf-calculator', 'EPF calculator'), ('national-pension-system-nps-calculator', 'NPS calculator'), ('retirement-calculator', 'Retirement calculator')]))

PPF_FAQ = [
    ('How much will ₹1.5 lakh a year in PPF give after 15 years?',
     f'About {inr(ppf(150000, R_PPF, 15))} at {R_PPF:g}%, if you deposit at the start of every year. You put in ₹22,50,000, so about {inr(ppf(150000, R_PPF, 15) - 2250000)} is interest, and all of it is tax-free.'),
    ('How much will ₹1,000 a month in PPF become in 15 years?',
     f'₹1,000 a month is ₹12,000 a year. At {R_PPF:g}% it grows to about {inr(ppf(12000, R_PPF, 15))} in 15 years on deposits of ₹1,80,000. Monthly deposits made before the 5th of each month earn almost the same.'),
    ('Can I extend my PPF account after 15 years?',
     'Yes, in blocks of 5 years, as many times as you want. To keep depositing, submit the extension form at your bank or post office within one year of maturity. If you do nothing, the account continues without deposits and still earns interest.'),
    ('Can I take a loan against my PPF account?',
     'Yes, from the 3rd to the 6th financial year. You can borrow up to 25% of the balance at the end of the second year before the year you apply, at 1% above the PPF rate. From the 7th year, partial withdrawals take the place of loans.'),
]

PPF_JS = FMT_JS + '''        function dispInv() { document.getElementById("inv-disp").innerHTML = (+document.getElementById("totinv").value).toLocaleString('en-IN'); }
        function dispAge() { document.getElementById("age-disp").innerHTML = document.getElementById("dage").value; }
        // Deposit at the start of every year; interest compounded once a year.
        function ppfValue(p, r, n) { var b = 0; for (var i = 0; i < n; i++) b = (b + p) * (1 + r / 100); return b; }
        function fdCalc() {
            dispInv(); dispAge();
            var p = +document.getElementById("totinv").value, r = +document.getElementById("ssyroi").value, n = +document.getElementById("dage").value;
            var m = ppfValue(p, r, n), inv = p * n, intr = m - inv;
            ngSet("rYrs", n); ngSet("rInv", ngInr(inv)); ngSet("rInt", ngInr(intr)); ngSet("rMat", ngInr(m));
            ngBar(inv, intr);
        }
        fdCalc();
'''

s = read(PPF)
s = fix(s, '''<label for="dage" class="form-label">Year of Contribution : <strong
                                                id="age-disp" class="fs-4">1</strong></label>
                                        <input type="range" class="form-range" min="1" max="15" step="1" value="0"
                                            id="dage" onchange="dispAge()">
                                        <div class="row">
                                            <span class="col">1</span>
                                            <span class="text-end col">15</span>''',
        '''<label for="dage" class="form-label">Years (15, then 5-year extensions) : <strong
                                                id="age-disp" class="fs-4">15</strong></label>
                                        <input type="range" class="form-range" min="15" max="50" step="5" value="15"
                                            id="dage" oninput="fdCalc()">
                                        <div class="row">
                                            <span class="col">15</span>
                                            <span class="text-end col">50</span>''')
s = fix(s, 'value="500" id="totinv" onchange="dispInv()">', 'value="150000" id="totinv" oninput="fdCalc()">')
s = s.replace('<strong class="fs-4" id="inv-disp">500</strong>', '<strong class="fs-4" id="inv-disp">1,50,000</strong>')
s = re.sub(r'(<strong class="fs-4" title="PPF interest rate [^"]*">)[\d.]+(</strong>)', rf'\g<1>{R_PPF:g}\g<2>', s)
s = re.sub(r'value="[\d.]+" id="ssyroi"', f'value="{R_PPF:g}" id="ssyroi"', s)
s = put_js(s, PPF_JS, 'function fdCalc')
PPF_READOUT = '''<label for="totinv" class="form-label float-end">₹
                                                    <strong class="fs-4" id="inv-disp">1,50,000</strong>
                                                </label>'''
s = modern_card(s, result_card('Your PPF at maturity', 'Maturity value', 'rMat',
                               [('Total deposited (<span id="rYrs">15</span> years)', 'rInv'), ('Total interest', 'rInt')], bar=('Deposited', 'Interest')),
                labels=[(PPF_READOUT, PPF_READOUT.replace('<label for=', '<output for=').replace('</label>', '</output>')),
                        ('>₹150000</span>', '>₹1,50,000</span>')])
s = put(s, 'a', PPF_A, '    <section class="mt-5" id="intro">')
s = put(s, 'b', PPF_B, '    <section class="mt-5" id="intro">')
s = put_faq(s, PPF_FAQ)
# stale or wrong statements
s = fix(s, 'A retirement scheme start from ₹500 - ₹150000 / year for Indian citezens.', 'Deposit ₹500 to ₹1,50,000 a year, for resident Indians.')
s = fix(s, 'Account holder can enjoy tax free interset on maturity. Account holder also get tax benifits under section 80C upto ₹1.5 lacs.',
        'The interest and maturity amount are tax-free, and deposits count for Section 80C (up to ₹1.5 lakh, old tax regime).')
s = fix(s, 'Premature withdrawl / closure also possible for the scheme.', 'Partial withdrawal and, in some cases, early closure are allowed.')
s = fix(s, 'It offers attractive interest rates along with tax benefits, making it a preferred choice for individuals seeking a low-risk investment avenue.',
        'It pays a fixed rate set by the government every quarter, and the interest is tax-free.')
s = fix(s, 'The interest rate on PPF is reviewed and set by the government annually. Historically, PPF has offered higher interest rates compared to other fixed-income instruments, making it an appealing choice for conservative investors.',
        f'The Ministry of Finance reviews the PPF rate every quarter. It is {R_PPF:g}% for {Q_PPF}.')
s = fix(s, 'If you are a Non-Resident Indian (NRI) looking for secure investment options in India, PPF is an excellent choice. NRIs are allowed to open and operate a PPF account, subject to certain conditions. This allows them to benefit from the scheme\'s attractive interest rates and tax benefits.',
        'NRIs cannot open a new PPF account. If you opened one while you lived in India and later became an NRI, you can keep depositing until it matures after 15 years, but you cannot extend it.')
s = fix(s, 'PPF offers competitive interest rates that are typically higher than regular savings accounts. The interest rates are revised periodically by the government, safeguarding investors against inflation.',
        'The rate is set by the government every quarter and applies to the whole balance. It is not linked to the stock market.')
s = fix(s, 'partial withdrawal facilities from the 7th year.', 'partial withdrawal once a year from the 7th financial year.')
s = fix(s, 'Indian citizens are enjoying the investment for retirement, risk free, tax free interest and tax exmption benifits from 1968. Huge tax benifit you can claim income deduction upto ₹1.5 lakh under the Income Tax law 80C in a financial year for your Public Provident Fund (PPF). Your deposited amount to PPF account are tax exmpted upto ₹1.5 lakh for every financial year but not more than that. Also the inerest earning from your PPF are tax free to you and don\'t comes under any tax slabs.',
        'PPF has been available since 1968. In the old tax regime, your deposits (up to ₹1.5 lakh a financial year) can be deducted from your income under Section 80C, together with your other 80C items. The new regime gives no 80C deduction. In both regimes the interest and the maturity amount are tax-free and do not fall under any tax slab.')
s = fix(s, 'Must be an Indian citizen to open a PPF account for themselves or on behalf of a minor. NRIs (Non resident Indians) are not eligible to open Public Provident Fund.',
        'Must be a resident Indian to open a PPF account for themselves or on behalf of a minor. NRIs cannot open a new account.')
s = fix(s, 'An Individual only run single account contribute to his Public Provident Fund (PPF) A/c and not eligible for another one.',
        'One person can hold only one PPF account (plus accounts opened as guardian for minors).')
s = fix(s, 'The account can be opened by an individual (18 year) or on behalf of a minor with gurdians.',
        'An adult opens it in their own name; a parent or guardian opens one for a minor.')
s = fix(s, 'Failing to do so could lead to account deactivation. However, reactivation is possible by paying a penalty.',
        'If you miss a year the account becomes discontinued; revive it by paying ₹500 for each missed year plus ₹50 a year as a fee.')
s = fix(s, 'The interest rate on a PPF account is determined by the government and is subject to change every quarter.',
        'The interest rate on a PPF account is set by the government and can change every quarter.')
s = fix(s, 'However, you can reactivate it by paying a penalty of ₹50.', 'You can revive it by paying ₹500 for each missed year plus a ₹50 fee for each.')
s = fix(s, 'Partial withdrawals from PPF can be made from the 6th financial year after the account is opened. For instance, if the account was opened on Feb 1, 2020, a withdrawal can be made from the financial year 2025-26 onwards.',
        'Partial withdrawals are allowed once a year from the 7th financial year, counting the year you open the account as the first. For instance, if the account was opened on 1 February 2020 (FY 2019-20), you can withdraw from FY 2025-26 onwards, up to 50% of the eligible balance.')
s = fix(s, 'There is no tax on partial/premature withdrawals from the PPF account.', 'There is no tax on PPF withdrawals.')
s = fix(s, 'You can contribute to your PPF account either on a monthly or annual basis.', 'You can deposit once a year or in several instalments; this calculator assumes one deposit at the start of each year.')
s = fix(s, 'your maximum annual deposits cannot exceed ₹150,000.', 'your total deposits in a financial year cannot exceed ₹1,50,000.')
s = s.replace('<strong>1. Indian Citizen :</strong>', '<strong>1. Resident Indian :</strong>').replace('<strong>2. Single Aaccount :</strong>', '<strong>2. Single Account :</strong>')
open(PPF, 'w', encoding='utf-8').write(finish(s))

# ==================================================================== SSY
R_SSY, Q_SSY = rate(SSY), quarter(SSY)
ssy_amt = [(inr(p), inr(p * 15), f'<b>{inr(ssy(p, R_SSY))}</b>', inr(ssy(p, R_SSY) - p * 15)) for p in (12000, 24000, 50000, 100000, 150000)]
yv = ssy_years(150000, R_SSY)
ssy_yr = [(y, y if True else '', inr(150000 * min(y, 15)), inr(yv[y])) for y in (1, 3, 5, 10, 15, 16, 18, 21)]
ssy_yr = [(y, f'{y}' , d, b) for y, _, d, b in ssy_yr]

SSY_A = section('a', 'ssy-table', f'''                            <h2 class="h3 my-3">SSY maturity table at {R_SSY:g}% ({Q_SSY})</h2>
                            <p class="lead fs-6">You deposit for the first 15 years; the account matures 21 years after it is opened. In the last 6 years nothing more goes in and the balance keeps earning interest. These figures match the calculator above.</p>
''' + table(['Yearly deposit', 'You deposit (15 years)', 'At maturity (21 years)', 'Interest'], ssy_amt, hide=(3,)) + f'''
                            <h3 class="h4 mt-4">Year by year: ₹1.5 lakh a year</h3>
''' + table(['End of year', 'Her age if opened at birth', 'Deposited so far', 'Balance'], [(y, y, d, b) for y, _, d, b in ssy_yr], hide=(1,)) + f'''
                            <p class="small text-muted mb-0">Each deposit is made at the start of the year and the balance earns {R_SSY:g}% a year, rounded to the rupee. The rate can change every quarter, so treat this as an estimate. Her age at maturity is her age at opening plus 21 — open it at 3 and the money is ready when she is 24.</p>''')

SSY_B = section('b', 'ssy-rules', '''                            <h2 class="h3 my-3">SSY rules in one place</h2>
''' + ul([
    '<b>Who can open:</b> a parent or legal guardian, for a girl below 10. One account per girl and at most two per family (a third is allowed for twins or triplets).',
    '<b>Deposit:</b> at least ₹250 and at most ₹1,50,000 in a financial year, in multiples of ₹50, for 15 years from opening.',
    '<b>Missed a year:</b> the account becomes a default account. You can revive it before 15 years by paying ₹250 for each missed year plus a ₹50 fee per year.',
    '<b>Interest:</b> worked out on the lowest balance between the 5th and the end of each month and added once a year. Deposit before the 5th of April (or of the month) to earn the most.',
    '<b>Partial withdrawal:</b> once she turns 18 or passes Class 10, up to 50% of the balance at the end of the previous financial year, for her education (fee receipt or admission letter needed).',
    '<b>Closing for marriage:</b> after she turns 18, from one month before to three months after the wedding.',
    '<b>Maturity:</b> 21 years from the date of opening. The girl runs the account herself once she is 18.',
    '<b>Tax:</b> deposits count for Section 80C (old tax regime only, within the ₹1.5 lakh limit). Interest and maturity are tax-free in both regimes.',
]) + links([('ppf-calculator', 'PPF calculator'), ('80c-tax-saving-calculator', '80C tax-saving planner'), ('goal-sip-calculator', 'Goal SIP calculator'),
            ('mahila-samman-savings-certificate-mssc-calculator', 'Mahila Samman Savings Certificate'), ('post-office-scheme-calculators', 'All Post Office schemes')]))

SSY_FAQ = [
    ('How much will I get if I deposit ₹1.5 lakh a year in SSY?',
     f'About {inr(ssy(150000, R_SSY))} after 21 years at {R_SSY:g}%. You deposit ₹22,50,000 over 15 years, so roughly {inr(ssy(150000, R_SSY) - 2250000)} is interest, all of it tax-free.'),
    ('How much will ₹1,000 a month in SSY become?',
     f'₹1,000 a month is ₹12,000 a year. Deposited for 15 years at {R_SSY:g}%, it grows to about {inr(ssy(12000, R_SSY))} at maturity on deposits of ₹1,80,000.'),
    ('Does my daughter\'s age change the SSY maturity amount?',
     'No. The account always runs 21 years with 15 years of deposits, so the amount depends only on what you deposit and the rate. Her age only decides when the money is ready: open at 2 and it matures when she is 23.'),
    ('What if I miss an SSY deposit?',
     'If you deposit less than ₹250 in a year, the account becomes a default account. You can revive it within the 15-year deposit period by paying ₹250 for each missed year plus ₹50 a year as a fee.'),
]

SSY_JS = FMT_JS + '''        function dispInv() { document.getElementById("inv-disp").innerHTML = (+document.getElementById("totinv").value).toLocaleString('en-IN'); }
        function dispAge() { document.getElementById("age-disp").innerHTML = document.getElementById("dage").value; }
        // Deposits at the start of each of the first 15 years; the balance earns interest yearly until year 21.
        function fdCalc() {
            dispInv(); dispAge();
            var p = +document.getElementById("totinv").value, r = +document.getElementById("ssyroi").value, age = +document.getElementById("dage").value;
            var b = 0;
            for (var y = 0; y < 21; y++) b = (b + (y < 15 ? p : 0)) * (1 + r / 100);
            var inv = p * 15, intr = b - inv, yr = new Date().getFullYear() + 21;
            ngSet("rInv", ngInr(inv)); ngSet("rInt", ngInr(intr)); ngSet("rMat", ngInr(b));
            ngSet("rAge", (age + 21) + " (around " + yr + ")");
            ngBar(inv, intr);
        }
        fdCalc();
'''

s = read(SSY)
s = fix(s, '''<input type="range" class="form-range" min="1000" max="150000" step="1000"
                                            value="250" id="totinv" onchange="dispInv()">''',
        '''<input type="range" class="form-range" min="250" max="150000" step="250"
                                            value="24000" id="totinv" oninput="fdCalc()">''')
s = s.replace('id="inv-disp">250</strong>', 'id="inv-disp">24,000</strong>')
s = fix(s, 'value="0"\n                                            id="dage" onchange="dispAge()">', 'value="0"\n                                            id="dage" oninput="fdCalc()">')
s = re.sub(r'value="[\d.]+" id="ssyroi"', f'value="{R_SSY:g}" id="ssyroi"', s)
s = put_js(s, SSY_JS, 'function fdCalc')
s = modern_card(s, result_card('Your SSY at maturity', 'Maturity value (21 years)', 'rMat',
                               [('Total deposited (15 years)', 'rInv'), ('Total interest', 'rInt'), ('Her age at maturity', 'rAge', 'col-12')],
                               bar=('Deposited', 'Interest')),
                labels=[('<span class="col">250</span>', '<span class="col">₹250</span>'),
                        ('<span class="text-end col">150000</span>', '<span class="text-end col">₹1,50,000</span>')])
s = put(s, 'a', SSY_A, '    <section id="intro">')
s = put(s, 'b', SSY_B, '    <section id="intro">')
s = s.replace('<p class="lead fs-6">How many years do I need to pay for Sukanya Samriddhi Yojana?</p>', '<p>How many years do I need to pay for Sukanya Samriddhi Yojana?</p>')
s = put_faq(s, SSY_FAQ)
s = fix(s, 'The scheme was launched by the Government of India in 2015 as part of the Beti Bachao, Beti Padhao campaign.',
        'The scheme was notified in December 2014 and launched in January 2015 as part of the Beti Bachao, Beti Padhao campaign.')
s = fix(s, 'The scheme offers competitive interest rates, typically higher than other savings options.',
        f'The rate is set by the government every quarter; it is {R_SSY:g}% for {Q_SSY}.')
s = fix(s, 'Partial withdrawals are allowed after the girl reaches 18 years for her education or marriage expenses.',
        'Up to 50% of the balance can be withdrawn for her education once she turns 18 or passes Class 10.')
s = fix(s, 'The account matures after 21 years from the date of opening or when the girl gets married, whichever is earlier.',
        'The account matures 21 years after opening. It can also be closed for her marriage after she turns 18.')
s = fix(s, 'The account can be opened for a girl child aged 10 or below and able to contribute.', 'The account can be opened for a girl below 10.')
s = fix(s, 'The account can be opened for a girl child aged 10 or below.', 'The account can be opened for a girl below 10.')
s = fix(s, 'Only two SSY accounts are allowed per family (for two girl children).', 'One account per girl and at most two per family (a third is allowed for twins or triplets).')
s = fix(s, 'Partial withdrawals are allowed for higher education or marriage purposes.', 'Partial withdrawal (up to 50%) is allowed for higher education after 18 or Class 10; the account can be closed for marriage after 18.')
s = fix(s, 'Contributions made towards SSY accounts are eligible for tax deductions under Section 80C of the Income Tax Act.',
        'Contributions made towards SSY accounts are eligible for tax deductions under Section 80C of the Income Tax Act in the old tax regime.')
s = fix(s, 'The scheme was launched on December 2, 2014.', 'It was notified on 2 December 2014 and launched on 22 January 2015.')
open(SSY, 'w', encoding='utf-8').write(finish(s))

# ==================================================================== NSC
R_NSC, Q_NSC = rate(NSC), quarter(NSC)
nsc_yr = []
for y in range(1, 6):
    a, b = nsc(100000, R_NSC, y - 1), nsc(100000, R_NSC, y)
    nsc_yr.append((y, inr(b - a), inr(b), 'Yes, as a fresh investment' if y < 5 else 'No — taxable, paid out'))
nsc_amt = [(inr(p), inr(nsc(p, R_NSC) - p), f'<b>{inr(nsc(p, R_NSC))}</b>') for p in (1000, 10000, 50000, 100000, 150000, 500000)]
I4 = nsc(100000, R_NSC, 4) - 100000

NSC_A = section('a', 'nsc-table', f'''                            <h2 class="h3 my-3">NSC interest table at {R_NSC:g}% ({Q_NSC})</h2>
                            <p class="lead fs-6">NSC interest is compounded once a year and paid with the deposit after 5 years. Nothing is paid out in between. The calculator above gives the same figures.</p>
''' + table(['You invest', 'Interest in 5 years', 'Maturity value'], nsc_amt) + f'''
                            <h3 class="h4 mt-4">Year by year on ₹1 lakh, and what counts for 80C</h3>
''' + table(['Year', 'Interest earned that year', 'Value at year end', 'Claim under 80C? (old regime)'], nsc_yr, hide=(3,)) + f'''
                            <p class="small text-muted mb-0">Rounded to the rupee. The interest of years 1 to 4 is treated as reinvested in NSC, so in the old regime you show it as income each year and can also claim it under Section 80C (within the ₹1.5 lakh limit). On ₹1 lakh that is {inr(I4)} over 4 years. The 5th year's interest is paid out and is only taxed. In the new regime there is no 80C, and the interest is taxed either way.</p>''')

NSC_B = section('b', 'nsc-rules', '''                            <h2 class="h3 my-3">NSC rules in one place</h2>
''' + ul([
    '<b>Who can buy:</b> resident individuals — single, or jointly with up to 3 adults. A guardian can buy for a minor, and a child of 10 or more can hold one in their own name. NRIs, HUFs and trusts cannot buy a new NSC.',
    '<b>Amount:</b> at least ₹1,000, then in multiples of ₹100. There is no upper limit.',
    '<b>Term:</b> 5 years. The rate on the day you invest stays fixed for the whole term.',
    '<b>Closing early:</b> only on the holder\'s death, by a court order, or when a lender to whom it is pledged takes it. If closed within one year, only the deposit is returned.',
    '<b>Loan:</b> you can pledge an NSC as security for a loan with a bank or other approved lender.',
    '<b>Tax:</b> the deposit counts for Section 80C in the old regime. The interest is taxable at your slab rate in both regimes; there is no TDS, so show it in your return.',
]) + links([('kvp-calculator', 'KVP calculator'), ('post-office-time-deposit-td-calculator', 'Post Office TD calculator'), ('ppf-calculator', 'PPF calculator'),
            ('80c-tax-saving-calculator', '80C tax-saving planner'), ('income-tax-calculator', 'Income tax calculator'), ('post-office-scheme-calculators', 'All Post Office schemes')]))

NSC_FAQ = [
    ('How much will ₹1 lakh in NSC give after 5 years?',
     f'About {inr(nsc(100000, R_NSC))} at {R_NSC:g}%, so {inr(nsc(100000, R_NSC) - 100000)} of interest. It is paid in one go at maturity.'),
    ('Can I claim NSC interest under Section 80C?',
     f'In the old tax regime, yes for the first 4 years: that interest is treated as reinvested, so you show it as income and claim the same amount under 80C. On ₹1 lakh at {R_NSC:g}% that is {inr(I4)} over 4 years. The 5th year\'s interest is only taxed.'),
    ('Is TDS deducted on NSC interest?',
     'No. NSC interest is not subject to TDS, so add it to your income yourself when you file your return (under "Income from other sources").'),
    ('What is the minimum amount for NSC?',
     '₹1,000, then in multiples of ₹100. There is no maximum, but only ₹1.5 lakh a year counts for Section 80C, together with your other 80C items.'),
]

NSC_JS = FMT_JS + '''        function dispInv() { document.getElementById("inv-disp").innerHTML = (+document.getElementById("totinv").value).toLocaleString('en-IN'); }
        function dispAge() {}
        // Compounded once a year for 5 years; paid at maturity.
        function kvpCalc() {
            dispInv();
            var p = +document.getElementById("totinv").value, r = +document.getElementById("ssyroi").value, y = +document.getElementById("dage").value;
            var a = p * Math.pow(1 + r / 100, y), ci = a - p, c80 = p * Math.pow(1 + r / 100, 4) - p;
            ngSet("rInv", ngInr(p)); ngSet("rInt", ngInr(ci)); ngSet("rMat", ngInr(a)); ngSet("r80c", ngInr(c80));
            ngBar(p, ci);
        }
        kvpCalc();
'''

s = read(NSC)
s = fix(s, '''<input type="range" class="form-range" min="1000" max="50000" step="1000"
                                            value="10000" id="totinv" onchange="dispInv()">
                                        <div class="row">
                                            <span class="col">1000</span>
                                            <span class="text-end col">50000</span>''',
        '''<input type="range" class="form-range" min="1000" max="500000" step="1000"
                                            value="10000" id="totinv" oninput="kvpCalc()">
                                        <div class="row">
                                            <span class="col">₹1,000</span>
                                            <span class="text-end col">₹5,00,000</span>''')
s = s.replace('id="inv-disp">10000</strong>', 'id="inv-disp">10,000</strong>')
s = re.sub(r'value="[\d.]+" id="ssyroi"', f'value="{R_NSC:g}" id="ssyroi"', s)
s = re.sub(r'(<p class="form-label">Rate of interest : <strong>)[\d.]+%', rf'\g<1>{R_NSC:g}%', s)
s = put_js(s, NSC_JS, 'function kvpCalc')
s = modern_card(s, result_card('Your NSC at maturity (5 years)', 'Maturity value', 'rMat',
                               [('Total investment', 'rInv'), ('Total interest', 'rInt'),
                                ('Interest you can add to 80C, years 1-4 (old regime)', 'r80c', 'col-12')], bar=('Investment', 'Interest')))
s = put(s, 'a', NSC_A, '    <section id="intro">')
s = put(s, 'b', NSC_B, '    <section id="intro">')
# broken FAQ markup (<p> ... </h3>) and a row without a column
s = s.replace('<p>How to open a National Savings Certificate (NSC) account?</h3>', '<p>How to open a National Savings Certificate (NSC) account?</p>')
s = s.replace('<p>National Savings Certificate is managed by which organization?</h3>', '<p>National Savings Certificate is managed by which organization?</p>')
if '<div class="col-12">\n                <p>The National Savings Certificate is issued' not in s:
    s = s.replace('            <div class="row">\n                <p>The National Savings Certificate is issued',
                  '            <div class="row">\n                <div class="col-12">\n                <p>The National Savings Certificate is issued', 1)
    s = s.replace('where you hold the NSC account.</p>\n            </div>', 'where you hold the NSC account.</p>\n                </div>\n            </div>', 1)
s = put_faq(s, NSC_FAQ)
s = fix(s, 'NSC is available to Indian citizens, including both residents and non-residents. Non-resident Indians (NRIs) are also eligible to invest in NSC.',
        'NSC is available to resident Indians. NRIs cannot buy a new NSC; one bought while resident can be held until maturity.')
s = fix(s, 'People of all ages, including minors, can invest in NSC. For minors, the NSC account can be opened and operated by a guardian on their behalf.',
        'People of all ages can invest. A guardian can buy one for a minor, and a child of 10 or more can hold one in their own name.')
s = fix(s, 'In the case of joint holdings, you can open a joint \'A\' type or \'B\' type certificate, and the maturity amount is payable either to both holders or to either of them, depending on the type of certificate.',
        'A joint NSC can have up to 3 adults: "Joint A" pays both or all holders together, "Joint B" pays any one of them.')
s = fix(s, 'However, it\'s important to note that the total investment across all NSC accounts should not exceed the permissible limit.', 'There is no overall upper limit.')
s = fix(s, 'Minors can also hold NSC accounts in their name. The guardian is responsible for the account until the minor reaches the age of maturity.',
        'A child of 10 or more can also hold one in their own name; otherwise the guardian runs it until the child turns 18.')
s = fix(s, 'Apart from individuals, NSCs can also be purchased by trusts, societies, and other organizations. The account should be operated as per the terms and conditions set by the respective post office or bank.',
        'Only individuals can buy NSC. Trusts, HUFs, societies and companies cannot.')
s = fix(s, 'There is no upper limit on the investment amount in NSC, but the minimum investment amount is INR 100.',
        'There is no upper limit on the investment amount in NSC; the minimum is ₹1,000, then in multiples of ₹100.')
s = fix(s, 'The minimum investment amount for NSC is INR 100, and there is no upper limit.', 'The minimum investment for NSC is ₹1,000 (then multiples of ₹100), and there is no upper limit.')
s = fix(s, 'The interest rate on NSC is subject to change, but it is generally higher than many other government-backed savings schemes.',
        f'The NSC rate is set by the government every quarter; it is {R_NSC:g}% for {Q_NSC}, and your rate stays fixed for 5 years.')
s = fix(s, 'The maturity value of NSC can be calculated using the NSC calculator provided by the Post Office. The interest earned on NSC is also eligible for tax benefits under Section 80C of the Income Tax Act.',
        'Use the calculator above or the table below it. In the old regime, the interest of the first 4 years can also be claimed under Section 80C because it is treated as reinvested.')
s = fix(s, 'Under Section 10(4B) of the Income Tax Act, any interest that accrues on an NSC is deemed to be reinvested and is eligible for a deduction under Section 80C.',
        'The interest of years 1 to 4 is treated as reinvested in NSC, so in the old regime it can be claimed under Section 80C in the year it is earned (the 5th year\'s interest is paid out, so it is only taxed).')
s = s.replace('>Tax Benefit Under Section 10(4B)<', '>Accrued interest and Section 80C<')
s = fix(s, 'Maturity Value = Principal amount * (1 + r/400)n', 'Maturity Value = Principal amount × (1 + r/100)<sup>n</sup>')
s = fix(s, 'n = the number of years the investment is held', 'n = 5 years (interest is compounded once a year)')
s = fix(s, 'The minimum investment amount is INR 100, and there is no maximum limit.', 'The minimum is ₹1,000 (then multiples of ₹100), and there is no maximum limit.')
s = fix(s, 'Yes, both resident and non-resident Indians (NRIs) are eligible to invest in NSC.', 'No. Only resident Indians can buy a new NSC. If you bought one before becoming an NRI, you can hold it until it matures.')
s = fix(s, 'NSCs can be used as collateral to secure loans, but they cannot be pledged as security for loans.',
        'Yes. You can pledge an NSC as security for a loan with a bank or other approved lender. Ask your lender whether it accepts NSC.')
s = fix(s, 'An individual must not be a non-resident Indian citizen. No age limit for an individual to invest in NSC. An investor can purchase NSC from an Indian Post Office for a maturity period of 5 years. The minimum investments must be Rs 100 and no maximum limit on the investment amount.',
        'You must be a resident Indian; there is no age limit. NSC runs for 5 years, the minimum is ₹1,000 (then multiples of ₹100) and there is no maximum.')
s = fix(s, 'No, NSC can no be closed before 5 years of time mark. Unless there is some exceptional cases such as a valid law court order or death of the account holder. If the NSC prematurely withdrawn within a year then no interest will be payable other than the investment amount.',
        'Only in special cases: the holder\'s death, a court order, or a lender taking a pledged certificate. If it is closed within one year, only the deposit is returned, with no interest.')
s = fix(s, 'The interest rate on NSC is subject to change, but it is generally competitive and often higher than many other government-backed savings schemes. You can check the current rate at your local post office or bank.',
        f'{R_NSC:g}% a year, compounded yearly, for {Q_NSC}. The government reviews it every quarter; the rate on the day you invest stays fixed for 5 years.')
s = fix(s, 'The maturity value of NSC can be calculated using the NSC calculator provided by the Post Office. It takes into account the principal amount, the prevailing interest rate, and the investment duration. The interest earned on NSC is also eligible for tax benefits under Section 80C of the Income Tax Act.',
        f'Maturity = deposit × (1 + {R_NSC / 100:g})<sup>5</sup>. ₹10,000 becomes about {inr(nsc(10000, R_NSC))}; use the calculator above for any amount.')
s = fix(s, 'The interest on NSC is calculated annually and compounded. The exact interest rate may vary and is set by the government. You can check with your post office or bank for the current rate.',
        f'Interest is compounded once a year at the rate fixed when you invest ({R_NSC:g}% for {Q_NSC}) and paid with the deposit after 5 years.')
s = fix(s, 'premature withdrawals nder certain conditions.', 'premature encashment in a few special cases (death, court order or a pledge).')
s = fix(s, 'The interest earned is added to your taxable income in the year it accrues and is taxed as per your applicable income tax slab.',
        'The interest is added to your taxable income each year as it accrues (most people do this so the reinvested part can be claimed under 80C) and taxed at your slab rate.')
open(NSC, 'w', encoding='utf-8').write(finish(s))

# ==================================================================== NPS
NPS_R, ANN_R, NPS_P = 10, 6, 60000      # assumed return, example annuity rate, ₹5,000 a month
nps_rows = [(a, 60 - a, inr(NPS_P * (60 - a)), f'<b>{inr(nps(NPS_P, NPS_R, 60 - a))}</b>' if a == 30 else inr(nps(NPS_P, NPS_R, 60 - a)))
            for a in (25, 30, 35, 40, 45, 50)]
C30 = nps(NPS_P, NPS_R, 30)


def split(c, ann):
    a = round(c * ann / 100)
    return round(c) - a, a, round(a * ANN_R / 100 / 12)


sp = [('Private sector / self-employed: 80% lump sum, 20% pension', *split(C30, 20)),
      ('Government employee: 60% lump sum, 40% pension', *split(C30, 40))]
sp_rows = [(t, inr(l), inr(a), inr(m)) for t, l, a, m in sp]

NPS_A = section('a', 'nps-corpus', f'''                            <h2 class="h3 my-3">NPS corpus at 60: ₹5,000 a month at an assumed {NPS_R}%</h2>
                            <p class="lead fs-6">NPS has no fixed rate: your money is invested in shares and bonds, so the return is not guaranteed. This table assumes {NPS_R}% a year to show how much the starting age matters. Change the expected return in the calculator above to try your own figure.</p>
''' + table(['Start at age', 'Years to 60', 'You invest', f'Corpus at 60 ({NPS_R}%, assumed)'], nps_rows, hide=(1,)) + f'''
                            <p class="small text-muted">₹60,000 a year paid at the start of each year, growing at {NPS_R}% a year — the same method as the calculator. Fund charges are not deducted.</p>
                            <h3 class="h4 mt-4">What the corpus turns into (start at 30: {inr(C30)})</h3>
''' + table(['Rule at 60', 'Lump sum', 'Buys a pension', f'Pension a month (example {ANN_R}% annuity)'], sp_rows, hide=(2,)) + f'''
                            <p class="small text-muted mb-0">Exit rules as on the site's <a href="/nps-vs-ppf-vs-epf-calculator">NPS vs PPF vs EPF</a> page: since December 2025, private-sector and self-employed members with a corpus above ₹12 lakh can take up to 80% as a lump sum and must use at least 20% for a pension; a corpus of ₹8 lakh or less can be withdrawn in full, and between ₹8 and ₹12 lakh up to ₹6 lakh comes as a lump sum. Government employees keep the 60/40 split. The {ANN_R}% annuity rate is only an example — the real rate depends on the insurer, the plan and your age when you buy it.</p>''')

NPS_B = section('b', 'nps-tiers-tax', f'''                            <h2 class="h3 my-3">Tier I vs Tier II, and the NPS tax deductions</h2>
''' + table(['', 'Tier I (pension account)', 'Tier II (optional)'], [
    ('Needed?', 'Yes, this is NPS', 'Optional; you need a Tier I account first'),
    ('Withdraw', 'Locked until 60; limited partial withdrawals', 'Any time'),
    ('Tax deduction (old regime)', '80CCD(1) within ₹1.5 lakh, plus ₹50,000 more under 80CCD(1B)', 'No deduction for most people'),
    ('At the end', 'Part lump sum, part pension (rules above)', 'All of it is yours to take'),
]) + ul([
    '<b>80CCD(1):</b> your own contribution counts within the same ₹1.5 lakh limit as PPF, EPF, ELSS and other 80C items. Old tax regime only.',
    '<b>80CCD(1B):</b> an extra ₹50,000 for your own NPS contribution, over and above ₹1.5 lakh. Old tax regime only. See the <a href="/80c-tax-saving-calculator">80C planner</a>.',
    '<b>80CCD(2):</b> your employer\'s contribution to your NPS is deductible in both the old and the new regime, up to a share of your basic salary and DA.',
    '<b>At 60:</b> up to 60% of the corpus taken as a lump sum is tax-free. The pension you receive is taxed as income every year.',
    '<b>Joining:</b> Indian citizens aged 18 to 70, resident or NRI, can open one Tier I account (you get a PRAN). Pay at least ₹1,000 a year to keep it active.',
]) + links([('nps-vs-ppf-vs-epf-calculator', 'NPS vs PPF vs EPF'), ('apy-calculator', 'Atal Pension Yojana calculator'), ('epf-calculator', 'EPF calculator'),
            ('ppf-calculator', 'PPF calculator'), ('retirement-calculator', 'Retirement calculator'), ('old-vs-new-tax-regime-calculator', 'Old vs new regime')]))

NPS_FAQ = [
    ('How much will ₹5,000 a month in NPS become by 60?',
     f'It depends on the return, which is not fixed. At an assumed {NPS_R}% a year, starting at 30 it grows to about {inr(C30)}; starting at 40, about {inr(nps(NPS_P, NPS_R, 20))}. Starting 10 years earlier more than doubles the corpus.'),
    ('How much pension will I get from NPS?',
     f'It depends on the part you use for an annuity and the annuity rate. On a corpus of {inr(C30)}, putting 20% into an annuity at an example rate of {ANN_R}% gives about {inr(split(C30, 20)[2])} a month; putting 40% gives about {inr(split(C30, 40)[2])} a month.'),
    ('What is the difference between NPS Tier I and Tier II?',
     'Tier I is the pension account: money is locked until 60 and it gets the 80CCD tax deductions in the old regime. Tier II is an optional savings account on top of Tier I: you can withdraw any time, but most people get no tax deduction for it.'),
    ('Is the extra ₹50,000 NPS deduction available in the new tax regime?',
     'No. 80CCD(1B), like 80C, is allowed only in the old regime. In the new regime only your employer\'s contribution under 80CCD(2) is deductible.'),
]

NPS_JS = FMT_JS + '''        function dispInv() { document.getElementById("inv-disp").innerHTML = (+document.getElementById("totinv").value).toLocaleString('en-IN'); }
        function dispRet() { document.getElementById("ret-disp").innerHTML = document.getElementById("ssyroi").value; }
        function dispAge() {
            var a = +document.getElementById("dage").value, m = document.getElementById("mage"), lo = a >= 60 ? a + 1 : 60;
            document.getElementById("age-disp").innerHTML = a;
            m.min = lo; document.getElementById("mdisp").innerHTML = lo;
            if (+m.value < lo) m.value = lo;
            matAge();
        }
        function dispAnut() { document.getElementById("anut-disp").innerHTML = document.getElementById("anut").value; }
        function dispArate() { document.getElementById("arate-disp").innerHTML = document.getElementById("arate").value; }
        function matAge() { document.getElementById("mage-disp").innerHTML = document.getElementById("mage").value; }
        // Yearly contribution at the start of each year, growing at the expected return until the maturity age.
        function npsCalc() {
            dispInv(); dispRet(); dispAge(); dispAnut(); dispArate();
            var p = +document.getElementById("totinv").value, r = +document.getElementById("ssyroi").value,
                a = +document.getElementById("dage").value, m = +document.getElementById("mage").value,
                ann = +document.getElementById("anut").value, ar = +document.getElementById("arate").value;
            var c = 0;
            for (var i = a; i < m; i++) c = (c + p) * (1 + r / 100);
            var annv = Math.round(c * ann / 100), lump = Math.round(c) - annv, pen = Math.round(annv * ar / 100 / 12);
            document.getElementById("rNote").hidden = c > 800000;
            ngSet("rYrs", (m - a) + (m - a == 1 ? " year" : " years")); ngSet("rInv", ngInr(p * (m - a)));
            ngSet("rAt", m); ngSet("rMat", ngInr(c)); ngSet("rLump", ngInr(lump)); ngSet("rAnn", ngInr(annv)); ngSet("rPen", ngInr(pen));
            ngBar(lump, annv);
        }
        npsCalc();
'''

s = read(NPS)
s = re.sub(r'                                    <div class="mb-3">\n                                        <p class="form-label">Rate of interest :\n\s*<strong>[\d.]+%</strong>\n\s*</p>\n\s*<input type="hidden" class="form-control" id="ssyroi" value="[\d.]+">\n                                    </div>',
           f'''                                    <div class="mb-3">
                                        <label for="ssyroi" class="form-label">Expected return (assumed, not guaranteed) : <strong
                                                id="ret-disp">{NPS_R}</strong>%</label>
                                        <input type="range" class="form-range" min="6" max="14" step="0.5" value="{NPS_R}" id="ssyroi" oninput="npsCalc()">
                                        <div class="row">
                                            <span class="col">6%</span>
                                            <span class="text-end col">14%</span>
                                        </div>
                                    </div>''', s)
assert 'id="ret-disp"' in s
s = s.replace('value="12000" id="totinv" onchange="dispInv()">', f'value="{NPS_P}" id="totinv" oninput="npsCalc()">')
s = s.replace('id="inv-disp">12000</strong>', 'id="inv-disp">60,000</strong>')
s = s.replace('value="37" id="dage" onchange="dispAge()">', 'value="30" id="dage" oninput="npsCalc()">')
s = s.replace('id="age-disp">37</strong>', 'id="age-disp">30</strong>')
s = s.replace('value="60" id="mage" onchange="matAge()">', 'value="60" id="mage" oninput="npsCalc()">')
s = s.replace('value="20" id="anut" onchange="dispAnut()">', 'value="20" id="anut" oninput="npsCalc()">')
s = s.replace('value="8" id="arate" onchange="dispArate()">', f'value="{ANN_R}" id="arate" oninput="npsCalc()">')
s = s.replace('''<label for="arate" class="form-label">Interest on Annuity <strong
                                                        id="arate-disp">8</strong>%</label>''', f'''<label for="arate" class="form-label">Annuity rate (example) <strong
                                                        id="arate-disp">{ANN_R}</strong>%</label>''')
s = s.replace('>Amount of Investment / Year : <strong', '>Amount of Investment / Year : ₹<strong')
s = put_js(s, NPS_JS, 'function npsCalc')
s = modern_card(s, result_card('Your NPS estimate', 'Corpus at <span id="rAt">60</span>', 'rMat',
                               [('You invest (<span id="rYrs">30 years</span>)', 'rInv'), ('Pension / month', 'rPen'),
                                ('Lumpsum Amount', 'rLump'), ('Annuity Value', 'rAnn')], bar=('Lumpsum', 'Annuity'),
                               note='<p class="small text-muted mt-3 mb-0" id="rNote" hidden>A corpus of ₹8 lakh or less can be taken in full (private sector, rules from December 2025).</p>'),
                labels=[('<span class="col">1000</span>', '<span class="col">₹1,000</span>'),
                        ('<span class="text-end col">144000</span>', '<span class="text-end col">₹1,44,000</span>')])
s = put(s, 'a', NPS_A, '    <section class="mt-5" id="intro">')
s = put(s, 'b', NPS_B, '    <section class="mt-5" id="intro">')
s = put_faq(s, NPS_FAQ)
s = fix(s, 'plan their finances accordingly. is a tool that can help investors estimate the returns on their PPF investments and plan their finances accordingly.',
        'plan their finances accordingly.')
s = fix(s, 'NPS can be opened by individuals aged between 18 and 65 years, making it accessible to a wide range of people.',
        'Indian citizens aged 18 to 70 can join, whether resident or NRI.')
s = fix(s, '<li class="list-group-item">Being a resident of India</li>', '<li class="list-group-item">Being an Indian citizen (resident or NRI)</li>')
s = fix(s, '<li class="list-group-item">Age between 18 and 65 years</li>', '<li class="list-group-item">Age between 18 and 70 years</li>')
s = fix(s, '<li class="list-group-item">Not having another NPS account</li>', '<li class="list-group-item">Only one Tier I account (PRAN) per person</li>')
s = fix(s, 'The minimum contribution amount for Tier 1 NPS accounts is Rs. 500 per month or Rs. 6,000 per year. For Tier 2 accounts, it varies based on the fund manager.',
        'Pay at least ₹1,000 a year into your Tier I account to keep it active. There is no upper limit; only the tax deduction is capped.')
s = fix(s, 'This article provides general information about the National Pension System and Sukanya Samriddhi Yojana. Please consult a financial advisor or visit the official websites of NPS and SSY for specific details and updates.',
        'This article gives general information about the National Pension System. Rules change; check the PFRDA or NPS Trust website, or a financial advisor, before you decide.')
s = fix(s, 'While contributions and returns are tax-exempt, withdrawals are taxable. However, you can use a portion of your corpus to purchase an annuity, which provides regular income and is also subject to taxation.',
        'Contributions can be deducted (old regime), growth inside NPS is not taxed, up to 60% of the corpus taken at 60 is tax-free, and the pension you receive is taxed as income.')
s = fix(s, 'Huge tax benifits can be availed by any Indian citizen on Income Tax deduction with NPS / National Pension System. Upto ₹2 lakh through u/s 80CCD (1), 80CCD (2) and 80CCD (1B) who have subscribed for NPS / National Pension System. In 80CCD (1) a subscriber can claim maximum deduction upto of ₹1.5 lakh in a financial year. Through u/s 80CCD (1B) can also save extra ₹50,000 on you Income Tax also you can claim 10% exemption on you Basic Salary behalf of the u/s 80CCD (2).',
        'In the old tax regime your own contribution can be deducted under 80CCD(1) within the ₹1.5 lakh 80C limit, and another ₹50,000 under 80CCD(1B), so up to ₹2 lakh in all. Your employer\'s contribution is deductible separately under 80CCD(2), in both regimes.')
s = fix(s, 'NPS offers attractive tax benefits to encourage retirement savings:', 'NPS gives these tax benefits:')
open(NPS, 'w', encoding='utf-8').write(finish(s))

# ==================================================================== PMJJBY and PMSBY
JJ_PREM, JJ_COVER, JJ_TO = 436, 200000, 55
SB_PREM, SB_TO = 20, 70
PRORATA = [('June – August', 436), ('September – November', 342), ('December – February', 228), ('March – May', 114)]
s = read(JJ)
for months, prem in PRORATA:     # the page's own pro-rata premiums
    assert f'<option value="{prem}">' in s, prem

BOTH = table(['', 'PMJJBY', 'PMSBY', 'Both together'], [
    ('Premium a year', f'₹{JJ_PREM}', f'₹{SB_PREM}', f'₹{JJ_PREM + SB_PREM}'),
    ('Death from illness or any other cause', '₹2 lakh', '—', '₹2 lakh'),
    ('Death in an accident', '₹2 lakh', '₹2 lakh', '₹4 lakh'),
    ('Total permanent disability from an accident', '—', '₹2 lakh', '₹2 lakh'),
    ('Partial permanent disability from an accident', '—', '₹1 lakh', '₹1 lakh'),
    ('Join at', '18 to 50 (cover up to 55)', '18 to 70', ''),
])
SAFE = ('Join only through your own bank or post office — at the branch, in net banking or in the bank\'s app. Nobody needs your PIN, OTP or password to enrol you; ignore calls that ask for them.')

jj_rows = [(a, JJ_TO - a, inr(JJ_PREM * (JJ_TO - a)), '₹2 lakh') for a in (18, 25, 30, 35, 40, 45, 50)]
JJ_A = section('a', 'pmjjby-table', f'''                            <h2 class="h3 my-3">PMJJBY premium and cover at a glance</h2>
                            <p class="lead fs-6">₹{JJ_PREM} a year buys ₹2 lakh of life cover for death from any cause. The cover year runs from 1 June to 31 May. If you join later in the year you pay less for the first year:</p>
''' + table(['You join in', 'First-year premium'], [(m, f'₹{p}') for m, p in PRORATA]) + f'''
                            <h3 class="h4 mt-4">What you pay if you renew every year until 55</h3>
''' + table(['Join at age', 'Years of cover (about)', f'Total premium at ₹{JJ_PREM}', 'Life cover'], jj_rows, hide=(3,)) + f'''
                            <p class="small text-muted">Assumes you join in June–August and renew every year; cover ends at 55. There is no maturity amount: nothing is paid back if the cover ends without a claim.</p>
                            <h3 class="h4 mt-4">PMJJBY and PMSBY together</h3>
''' + BOTH + f'''
                            <p class="small text-muted mb-0">PMJJBY pays on death from any cause, so in an accident both schemes pay. ₹2 lakh is a small cover for most families; it is a useful base, not a full replacement for a term plan. Also see the <a href="/pradhan-mantri-suraksha-bima-yojana-pmsby-calculator">PMSBY calculator</a>.</p>''')

JJ_B = section('b', 'pmjjby-rules', '''                            <h2 class="h3 my-3">PMJJBY rules in one place</h2>
''' + ul([
    '<b>Who can join:</b> anyone aged 18 to 50 with a savings account at a bank or post office who agrees to auto-debit. If you join before 50 you can renew every year until 55.',
    f'<b>Premium:</b> ₹{JJ_PREM} a year, auto-debited from your account on or before 31 May. Keep enough balance on that date, or the cover lapses for the year.',
    '<b>Cover:</b> ₹2 lakh to your nominee if you die from any cause while the cover is active. There is no maturity, surrender or disability benefit.',
    '<b>Waiting period:</b> no claim is paid for a death (other than by accident) within 30 days of joining or rejoining.',
    '<b>One policy per person:</b> even if you have several bank accounts. Extra policies are cancelled and their premium refunded. Other life insurance you hold does not stop you from joining.',
    '<b>Claim:</b> the nominee gives the claim form, death certificate and discharge receipt to the bank or post office where the account is.',
    '<b>Tax:</b> the premium can count for Section 80C in the old tax regime, within the ₹1.5 lakh limit.',
    SAFE,
]) + links([('pradhan-mantri-suraksha-bima-yojana-pmsby-calculator', 'PMSBY calculator'), ('apy-calculator', 'Atal Pension Yojana calculator'),
            ('80c-tax-saving-calculator', '80C tax-saving planner'), ('retirement-pension-calculators', 'Retirement and pension calculators')]))

JJ_FAQ = [
    ('What is the PMJJBY premium if I join in the middle of the year?',
     'The cover year runs from 1 June to 31 May. Join in June–August and you pay ₹436; September–November ₹342; December–February ₹228; March–May ₹114. From the next 1 June you pay the full ₹436.'),
    ('Up to what age does PMJJBY cover me?',
     f'You can join between 18 and 50 and keep renewing every year until 55. Join at 30 and renew every year, and you pay about {inr(JJ_PREM * 25)} in premiums over 25 years for ₹2 lakh of cover.'),
    ('Can I have both PMJJBY and PMSBY?',
     f'Yes. Together they cost ₹{JJ_PREM + SB_PREM} a year. Death from illness pays ₹2 lakh (PMJJBY); death in an accident pays ₹4 lakh, because both schemes pay.'),
    ('Does PMJJBY pay anything back if there is no claim?',
     'No. It is pure life cover for one year at a time, with no maturity or surrender value. The premium buys protection for that year only.'),
]

JJ_JS = FMT_JS + '''        function dispRate() {
            var v = document.getElementById("mnths").value;
            document.getElementById("prmumrate").value = v;
            document.getElementById("prmumrate-disp").innerHTML = v;
        }
        function dispAge() { document.getElementById("age-disp").innerHTML = document.getElementById("dage").value; }
        // First year at the pro-rata premium for the months chosen, then ₹436 every year; cover ends at 55.
        function pmjjbyCalc() {
            dispRate(); dispAge();
            var first = +document.getElementById("prmumrate").value, age = +document.getElementById("dage").value, yrs = 55 - age;
            var total = first + 436 * (yrs - 1);
            ngSet("rFirst", ngInr(first)); ngSet("rNext", ngInr(436)); ngSet("rCover", ngInr(200000)); ngSet("rYrs", yrs);
            ngSet("rTotal", ngInr(total));
        }
        pmjjbyCalc();
'''

s = put_js(s, JJ_JS, 'function pmjjbyCalc')
s = modern_card(s, result_card('Your PMJJBY cover', 'Life cover (death from any cause)', 'rCover',
                               [('First-year premium', 'rFirst'), ('Premium every year after that', 'rNext'),
                                ('Years of cover until 55 (about)', 'rYrs'), ('Total premium if you renew until 55', 'rTotal')]))
s = s.replace('onchange="dispRate();"', 'onchange="pmjjbyCalc();"')
s = s.replace('''<input type="range" class="form-range" min="18" max="50" step="1" value="37"
                                            id="dage" onchange="dispAge()">''', '''<input type="range" class="form-range" min="18" max="50" step="1" value="30"
                                            id="dage" oninput="pmjjbyCalc()">''')
s = s.replace('id="age-disp">37</strong>', 'id="age-disp">30</strong>')
s = s.replace('                                    <canvas id="myChart"></canvas>\n', '')
s = put(s, 'a', JJ_A, '    <section id="intro">')
s = put(s, 'b', JJ_B, '    <section id="intro">')
s = put_faq(s, JJ_FAQ)
s = fix(s, 'An investment calculator for PMJJBY can help investors estimate the premium amount and the sum assured under the scheme.',
        'You can join until 50 and keep the cover until 55. The calculator shows your first-year premium and what you pay if you renew every year.')
s = fix(s, 'Individuals can enroll in the scheme during specified enrollment periods. Usually, it\'s between June 1 and May 31 each year.',
        'You can join at any time. The cover year runs from 1 June to 31 May, and joining later in the year costs less for the first year.')
s = fix(s, 'scheme, and it oes not require a medical examination for enrollment.', 'scheme, and it does not require a medical examination for enrollment.')
s = fix(s, 'Premiums paid under PMJJBY are eligible for tax benefits under Section 80C of the Income Tax Act.',
        'Premiums paid under PMJJBY can be claimed under Section 80C in the old tax regime.')
s = fix(s, '<h2 class="h4 my-5">Who is Eligible for PMSBY?</h2>', '<h2 class="h4 my-5">Who is Eligible for PMJJBY?</h2>')
s = fix(s, '<h2 class="h4 my-5">Claim Process for PMSBY</h2>', '<h2 class="h4 my-5">Claim Process for PMJJBY</h2>')
s = fix(s, 'You can enroll in the scheme during specific enrollment periods. Usually, the enrollment period is between June 1 and May 31 each year. It\'s essential to enroll during this period to be eligible.',
        'You can join at any time of the year. The cover runs from 1 June to 31 May and is renewed by auto-debit each year.')
s = fix(s, 'You should not already have an existing life insurance policy under the same scheme. If you have a similar life insurance policy, you may not be eligible for PMJJBY.',
        'You can hold only one PMJJBY policy, even if you have several bank accounts. Other life insurance you hold does not stop you from joining.')
s = fix(s, 'Additionally, there may be changes and updates to the program after my last knowledge update in September 2021.', '')
s = fix(s, 'A PMJJBY investment calculator is a tool that takes into account two main inputs: the age of the investor and the sum assured. Based on these inputs, the calculator estimates the premium amount that the investor will need to pay to receive the chosen sum assured. To calculate the premium amount for a PMJJBY policy, the calculator uses a formula that takes into account the age of the investor, the sum assured, and the mortality rate.',
        'The premium does not depend on your age: everyone pays ₹436 a year for ₹2 lakh of cover. The calculator takes the months you join in (for the first-year premium) and your age (for how many years you can renew until 55), and adds up what you would pay.')
s = re.sub(r'\n\s*<p class="lead fs-6"><strong>Understanding the Impact of Age : </strong>.*?</p>', '', s, count=1, flags=re.S)
s = re.sub(r'\n\s*<p class="lead fs-6"><strong>Choosing the Right Sum Assured : </strong>.*?</p>', '', s, count=1, flags=re.S)
s = fix(s, 'PMJJBY offers tax benefits under Section 80C of the Income Tax Act, which allows investors to claim deductions on the premium amount paid for the scheme. By using a PMJJBY investment calculator, investors can ensure that they take full advantage of these tax benefits.',
        'In the old tax regime the premium can be claimed under Section 80C.')
s = fix(s, 'paid to your nominee (or to you, for disability) if a claim arises.', 'paid to your nominee if you die while covered.')
s = fix(s, 'A fixed deposit investment calculator is a valuable tool for anyone looking to plan for their financial future. By using a fixed deposit investment calculator, individuals can estimate the amount of money they can save over time and make informed decisions about their investments. Whether you\'re planning for future expenses, comparing different investment options, determining the impact of interest rates, creating a savings plan, or ensuring a safe investment, a fixed deposit investment calculator can help you achieve your financial goals. So if you\'re ready to take control of your finances and plan for your future, start using a fixed deposit investment calculator today!',
        f'PMJJBY gives ₹2 lakh of life cover for ₹{JJ_PREM} a year with no medical test. It is a low-cost base cover for anyone aged 18 to 50 with a savings account. Add PMSBY for ₹{SB_PREM} more to double the payout on accidental death, and check whether your family needs a larger term plan on top.')
s = fix(s, 'member shall be one who is a legal heir and submits a succession certificate or legal heir certificate issued by a competent court or authority. visible means. No claim shall be payable in case of death occurring within 30 days from the date of joining/rejoining the policy, except in case of death due to accident.',
        'Inform the bank as soon as you can and submit the claim form with the death certificate. If there is no nominee, the legal heir claims with a succession or legal heir certificate. No claim is paid for a death within 30 days of joining or rejoining, unless it is due to an accident.')
open(JJ, 'w', encoding='utf-8').write(finish(s))

sb_rows = [(a, SB_TO - a, inr(SB_PREM * (SB_TO - a))) for a in (18, 25, 30, 40, 50, 60, 65)]
SB_A = section('a', 'pmsby-table', f'''                            <h2 class="h3 my-3">PMSBY cover and premium at a glance</h2>
                            <p class="lead fs-6">₹{SB_PREM} a year buys accident cover from 1 June to 31 May. It pays only for death or disability caused by an accident.</p>
''' + table(['If an accident causes', 'PMSBY pays'], [('Death', '₹2 lakh, to your nominee'), ('Total permanent disability', '₹2 lakh, to you'),
                                                  ('Partial permanent disability', '₹1 lakh, to you')]) + f'''
                            <h3 class="h4 mt-4">What you pay if you renew every year until 70</h3>
''' + table(['Join at age', 'Years of cover (about)', f'Total premium at ₹{SB_PREM}'], sb_rows) + f'''
                            <h3 class="h4 mt-4">PMSBY and PMJJBY together</h3>
''' + BOTH + f'''
                            <p class="small text-muted mb-0">PMSBY covers accidents only. For death from illness you need life cover such as <a href="/pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator">PMJJBY</a> (₹{JJ_PREM} a year, join by 50).</p>''')

SB_B = section('b', 'pmsby-rules', '''                            <h2 class="h3 my-3">PMSBY rules in one place</h2>
''' + ul([
    '<b>Who can join:</b> anyone aged 18 to 70 with a savings account at a bank or post office who agrees to auto-debit. One policy per person, even with several accounts.',
    f'<b>Premium:</b> ₹{SB_PREM} a year, auto-debited on or before 31 May for the cover year 1 June to 31 May. Keep enough balance on that date.',
    '<b>What is covered:</b> death or permanent disability from an accident, including natural calamities and murder. Suicide is not covered, and neither is death from illness.',
    '<b>Claim:</b> submit the claim form to your bank branch within 30 days of the accident, with the documents the bank asks for.',
    '<b>Tax:</b> the premium does not qualify for Section 80C.',
    SAFE,
]) + links([('pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator', 'PMJJBY calculator'), ('apy-calculator', 'Atal Pension Yojana calculator'),
            ('retirement-pension-calculators', 'Retirement and pension calculators'), ('post-office-scheme-calculators', 'Post Office schemes')]))

SB_FAQ = [
    ('How much does PMSBY pay?',
     '₹2 lakh for accidental death or total permanent disability, and ₹1 lakh for partial permanent disability. The premium is ₹20 a year.'),
    ('What is the age limit for PMSBY?',
     f'18 to 70. Join at 30 and renew every year until 70, and you pay about {inr(SB_PREM * 40)} in premiums over 40 years.'),
    ('Is PMSBY enough on its own?',
     f'It covers accidents only. Most people pair it with PMJJBY (₹{JJ_PREM} a year, join by 50), which pays ₹2 lakh on death from any cause; together they pay ₹4 lakh on accidental death for ₹{JJ_PREM + SB_PREM} a year.'),
    ('Can I join PMSBY through more than one bank?',
     'No. You can have only one PMSBY policy. If you join through two accounts, the extra one is cancelled.'),
]

SB_JS = FMT_JS + '''        function dispAge() { document.getElementById("age-disp").innerHTML = document.getElementById("dage").value; }
        // ₹20 every year; cover can be renewed until 70.
        function pmsbyCalc() {
            dispAge();
            var age = +document.getElementById("dage").value, yrs = Math.max(70 - age, 1);
            ngSet("rPrem", ngInr(20)); ngSet("rCover", ngInr(200000)); ngSet("rPart", ngInr(100000)); ngSet("rYrs", yrs);
            ngSet("rTotal", ngInr(20 * yrs));
        }
        pmsbyCalc();
'''

s = read(SB)
s = put_js(s, SB_JS, 'function pmsbyCalc')
s = modern_card(s, result_card('Your PMSBY cover', 'Accidental death or total disability', 'rCover',
                               [('Premium / Year', 'rPrem'), ('Partial permanent disability', 'rPart'),
                                ('Years of cover until 70 (about)', 'rYrs'), ('Total premium if you renew until 70', 'rTotal')]))
s = s.replace('''<input type="range" class="form-range" min="18" max="70" step="1" value="37"
                                                id="dage" onchange="dispAge()">''', '''<input type="range" class="form-range" min="18" max="70" step="1" value="30"
                                                id="dage" oninput="pmsbyCalc()">''')
s = s.replace('id="age-disp">37</strong>', 'id="age-disp">30</strong>')
s = s.replace('                                    <canvas id="myChart"></canvas>\n', '')
s = put(s, 'a', SB_A, '    <section id="intro">')
s = put(s, 'b', SB_B, '    <section id="intro">')
s = put_faq(s, SB_FAQ)
s = fix(s, 'Pradhan Mantri Suraksha Bima Yojana (PMSBY) is a government-backed life insurance scheme that provides financial protection to the family of the policyholder in the event of their untimely death. The scheme is available to individuals between the ages of 18 and 70 and offers different levels of coverage at an affordable premium. An investment calculator for PMSBY can help investors estimate the premium amount and the sum assured under the scheme.',
        'Pradhan Mantri Suraksha Bima Yojana (PMSBY) is a government-backed accident insurance scheme. For ₹20 a year it pays ₹2 lakh on accidental death or total permanent disability and ₹1 lakh on partial permanent disability. Anyone aged 18 to 70 with a savings account can join.')
s = fix(s, '<h2 class="h4 my-5">Tax benifits for Pradhan Mantri Jeevan Jyoti Bima Yojana (PMJJBY)</h2>', '<h2 class="h4 my-5">PMSBY and tax</h2>')
s = fix(s, 'The Pradhan Mantri Jeevan Jyoti Bima Yojana (PMSBY) is a government-backed life insurance scheme in India, aimed at providing life insurance coverage to individuals at an affordable premium. It is not primarily designed to provide tax benefits, but it does offer a few indirect financial advantages. Here\'s what you need to know about the tax implications of PMSBY:',
        'PMSBY is accident insurance, not a tax-saving product. Here\'s what you need to know:')
s = re.sub(r'\n\s*<p class="lead fs-6"><strong>3\. Tax on Interest : </strong>.*?</p>', '', s, count=1, flags=re.S)
s = re.sub(r'\n\s*<p class="lead fs-6"><strong>4\. Service Tax and GST : </strong>.*?</p>', '', s, count=1, flags=re.S)
s = fix(s, 'A PMSBY investment calculator is a tool that takes into account two main inputs: the age of the investor and the sum assured. Based on these inputs, the calculator estimates the premium amount that the investor will need to pay to receive the chosen sum assured. To calculate the premium amount for a PMSBY policy, the calculator uses a formula that takes into account the age of the investor, the sum assured, and the mortality rate.',
        'The premium does not depend on your age: everyone pays ₹20 a year for the same cover. The calculator takes your age to show how many years you can renew until 70 and what you would pay in all.')
s = re.sub(r'\n\s*<p class="lead fs-6"><strong>Understanding the Impact of Age : </strong>.*?</p>', '', s, count=1, flags=re.S)
s = re.sub(r'\n\s*<p class="lead fs-6"><strong>Choosing the Right Sum Assured : </strong>.*?</p>', '', s, count=1, flags=re.S)
s = fix(s, 'PMSBY offers tax benefits under Section 80C of the Income Tax Act, which allows investors to claim deductions on the premium amount paid for the scheme. By using a PMSBY investment calculator, investors can ensure that they take full advantage of these tax benefits.',
        'The PMSBY premium does not qualify for Section 80C, so there is no tax deduction to plan for.')
s = fix(s, 'investors can estimate the premium amount they will need to pay to receive their desired life insurance coverage.', 'you can see the premium and the accident cover it buys.')
s = fix(s, 'ensure that they have sufficient life insurance coverage to protect their loved ones in the event of their untimely death.', 'check whether accident cover alone is enough for your family.')
s = fix(s, 'A PMSBY investment calculator is a useful tool for investors looking to secure their future and protect their loved ones from financial hardships in the event of their untimely death. By using a PMSBY investment calculator, investors can estimate the premium amount and sum assured they will receive under the scheme, make informed decisions about their investments, and plan for their future. Whether you\'re an investor looking to secure your future or someone interested in investing in PMSBY, a PMSBY investment calculator can help you achieve your financial goals. So if you\'re ready to start investing in your future, start using a PMSBY investment calculator today!',
        f'PMSBY gives ₹2 lakh of accident cover for ₹{SB_PREM} a year to anyone aged 18 to 70 with a savings account. It pays nothing for death from illness, so pair it with PMJJBY or a term plan for life cover.')
open(SB, 'w', encoding='utf-8').write(finish(s))
subprocess.run([sys.executable, 'tools/sync-faq-schema.py', '--fix', PPF, SSY, NSC, NPS, JJ, SB], check=True, stdout=subprocess.DEVNULL)
print('PPF', R_PPF, 'SSY', R_SSY, 'NSC', R_NSC, Q_PPF)
