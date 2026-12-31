"""Deeper SBI FD / RD / savings pages (English): a working calculator and tables that don't depend on one quoted rate.

SBI changes its rates often and we can't check sbi.co.in from the build machine, so the pages print no "current SBI
rate". Instead: the visitor types the rate from sbi.co.in, and the tables show results across a range of rates.
Rules quoted are long-standing ones; each is phrased so a reader checks the bank's own page for the exact figure.

Idempotent: blocks sit between <!-- sbi-deep:* --> markers; calculator fixes check before replacing.
Run after editing, then:  python3 tools/sync-faq-schema.py --fix sbi-sb-calculator.html
"""
import json, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
TD5 = float(re.search(r'([\d.]+)% \(5 years\)', open('post-office-time-deposit-td-calculator.html', encoding='utf-8').read()).group(1))
RATES = (6.0, 6.25, 6.5, 6.75, 7.0, 7.25)
YRS = (1, 2, 3, 5, 10)
SBI = '<a href="https://sbi.co.in/web/interest-rates/deposit-rates" rel="noopener" target="_blank">sbi.co.in → Interest rates → Deposit rates</a>'


def inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


fd = lambda p, r, y: p * (1 + r / 400) ** (4 * y)
rd = lambda m, r, y: m * ((1 + r / 400) ** (4 * y) - 1) / (1 - (1 + r / 400) ** (-1 / 3))


def table(cap, head, rows, note, hide=2):
    hide = hide if isinstance(hide, tuple) else (hide,)
    hc = lambda i: ' class="d-none d-sm-table-cell"' if i in hide else ''
    th = ''.join(f'<th scope="col"{hc(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join((f'<th scope="row" class="text-nowrap">{c}</th>' if i == 0 else f'<td{hc(i)}>{c}</td>') for i, c in enumerate(r)) + '</tr>' for r in rows)
    return (f'<p class="small text-muted mb-1">{cap}</p><div class="table-responsive"><table class="table table-sm lead fs-6 align-middle">'
            f'<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div><p class="small text-muted">{note}</p>')


def card(h, body):
    return f'''<div class="card shadow border-0 my-4"><div class="card-body px-4 px-md-5"><h2 class="h3 my-3">{h}</h2>{body}</div></div>'''


def faq_html(qa):
    return ''.join(f'<p>{q}</p>\n<p class="lead fs-6">{a}</p>\n' for q, a in qa)


def section(sid, inner):
    return f'''<!-- sbi-deep:{sid} -->
    <section class="my-5" id="{sid}">
        <div class="container"><div class="row"><div class="col-12">
{inner}
        </div></div></div>
    </section>
<!-- /sbi-deep:{sid} -->
'''


def ul(items):
    return '<ul class="lead fs-6">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


yh = ['Rate'] + [f'{y} year{"s" if y > 1 else ""}' for y in YRS]
tax = ('<b>Tax:</b> interest is added to your income and taxed at your slab rate. SBI cuts TDS when a year\'s interest at the bank '
       'crosses ₹50,000 (₹1 lakh for senior citizens); if your total income is below the taxable limit, give Form 15G (15H if 60+).')
safe = '<b>Safety:</b> deposits are insured by DICGC up to ₹5 lakh per depositor per bank, savings and deposits together.'

# ---------------- FD
FD_Q = [
    ('How much will I get on a ₹1 lakh SBI FD for 5 years?',
     f'It depends on the rate on the day you open it. At 6.5% a year you get about {inr(fd(1e5, 6.5, 5))}; at 7% about {inr(fd(1e5, 7, 5))} '
     '(interest compounded every quarter). Enter SBI\'s current rate in the calculator above for your exact figure.'),
    ('Do senior citizens get a higher FD rate at SBI?',
     'Yes. Customers aged 60 and above get extra interest, usually about 0.50% a year, and more on some longer deposits. Check the senior-citizen column on SBI\'s rate page.'),
    ('Can I break an SBI FD before maturity?',
     'Yes, except the 5-year Tax Saver FD. You get the rate for the period the money actually stayed, minus a penalty (traditionally 0.5% for deposits up to ₹5 lakh and 1% above). Ask the branch for the current rule.'),
    ('Is TDS cut on SBI FD interest?',
     'Yes, once your interest from SBI in a financial year crosses ₹50,000 (₹1 lakh for senior citizens). Submit Form 15G or 15H if your income is below the taxable limit.'),
]
FD = section('sbi-fd-guide', card('SBI FD maturity on ₹1 lakh at different rates', table(
    'Maturity value of ₹1,00,000, interest compounded quarterly',
    yh, [[f'{r:g}%'] + [inr(fd(1e5, r, y)) for y in YRS] for r in RATES],
    f'Find SBI\'s rate for your tenure on {SBI}, then read across. For ₹5 lakh, multiply by 5. Short deposits (under 6 months) earn simple interest.', hide=(2, 3)))
    + '<h2 class="h3 mt-4">SBI FD rules worth knowing</h2>' + ul([
        '<b>Tenure:</b> 7 days to 10 years. The rate is fixed for the whole term on the day you open it.',
        '<b>Senior citizens (60+):</b> extra interest on top of the normal rate, usually about 0.50%.',
        '<b>Payout:</b> take interest every month or quarter, or let it compound and collect it all at maturity (the calculator assumes this).',
        '<b>Tax Saver FD:</b> a 5-year FD that qualifies for the Section 80C deduction up to ₹1.5 lakh a year under the old tax regime; it can\'t be broken early.',
        '<b>Breaking early:</b> allowed for normal FDs with a small penalty on the rate.',
        tax, safe])
    + '<h2 class="h3 mt-4">SBI FD or Post Office Time Deposit?</h2>'
    + f'<p class="lead fs-6">The Post Office 5-year Time Deposit pays {TD5:g}% this quarter, is backed by the Government of India with no ₹5 lakh cap, and also qualifies for 80C. '
      'An SBI FD gives any tenure, monthly payout and easy online opening on YONO. Compare: <a href="/post-office-time-deposit-td-calculator">Post Office TD calculator</a> · '
      '<a class="ng-compare" href="/bank-fd-calculator#sbi">SBI vs 10 other banks</a> · <a href="/senior-citizens-savings-scheme-scss-calculator">SCSS for 60+</a>.</p>'
    + '<h2 class="h3 mt-4">SBI FD questions</h2>\n' + faq_html(FD_Q))

# ---------------- RD
RD_Q = [
    ('How much will I get if I put ₹5,000 a month in an SBI RD for 5 years?',
     f'You deposit ₹3,00,000. At 6.5% a year you get about {inr(rd(5000, 6.5, 5))}; at 7% about {inr(rd(5000, 7, 5))}. Enter SBI\'s current rate above for your figure.'),
    ('What is the minimum amount for an SBI RD?',
     'SBI accepts recurring deposits from a small monthly amount (₹100 and up in multiples). The tenure can be 1 to 10 years.'),
    ('Is the SBI RD rate the same as the FD rate?',
     'SBI generally pays the FD rate for the same tenure on recurring deposits, with the same extra for senior citizens. Check SBI\'s rate page for the tenure you pick.'),
    ('Is TDS cut on SBI RD interest?',
     'Yes. RD interest is added to your FD interest at SBI for the TDS limit (₹50,000 a year, ₹1 lakh for senior citizens). Form 15G or 15H stops it if your income is below the taxable limit.'),
]
RD = section('sbi-rd-guide', card('SBI RD maturity on ₹5,000 a month at different rates', table(
    'Maturity value of ₹5,000 a month, interest compounded quarterly',
    yh, [[f'{r:g}%'] + [inr(rd(5000, r, y)) for y in YRS] for r in RATES],
    f'You deposit ₹60,000 a year. Find SBI\'s rate for your tenure on {SBI}. For ₹10,000 a month, double the figure; for ₹1,000, divide by 5.', hide=(2, 3)))
    + '<h2 class="h3 mt-4">SBI RD rules worth knowing</h2>' + ul([
        '<b>Tenure:</b> 1 to 10 years, in months. The rate is fixed on the day you open the RD.',
        '<b>Instalments:</b> pay the same amount every month; set up auto-debit from your SBI account so you don\'t miss one (late instalments attract a small penalty).',
        '<b>Senior citizens (60+):</b> extra interest, as on FDs.',
        '<b>Closing early:</b> allowed, with a penalty on the rate, like an FD.',
        tax, safe])
    + '<h2 class="h3 mt-4">SBI RD or Post Office RD?</h2>'
    + '<p class="lead fs-6">The Post Office RD is fixed at 5 years and backed by the Government of India; an SBI RD lets you choose 1 to 10 years and gives senior citizens a higher rate. '
      'Compare: <a href="/post-office-rd-calculator">Post Office RD calculator</a> · <a class="ng-compare" href="/bank-rd-calculator#sbi">SBI vs 10 other banks</a> · <a href="/sbi-fd-calculator">SBI FD calculator</a>.</p>'
    + '<h2 class="h3 mt-4">SBI RD questions</h2>\n' + faq_html(RD_Q))

# ---------------- Savings
BAL = (25000, 50000, 100000, 200000, 500000, 1000000)
SBR = (2.5, 2.7, 3.0)
SB_Q = [
    ('How much interest will I get on ₹1 lakh in an SBI savings account?',
     f'At 2.5% a year, about ₹2,500 a year (roughly ₹208 a month); at 3%, about ₹3,000. Check SBI\'s current savings rate on sbi.co.in. The same ₹1 lakh in a 1-year FD at 6.5% earns about {inr(fd(1e5, 6.5, 1) - 1e5)}.'),
    ('Is interest on an SBI savings account taxable?',
     'Yes, but under the old tax regime Section 80TTA lets you deduct up to ₹10,000 a year of savings interest (80TTB allows ₹50,000 of savings and deposit interest for senior citizens). No TDS is cut on savings interest.'),
]
SB = section('sbi-sb-guide', card('Yearly interest on an SBI savings balance', table(
    'Yearly interest by balance, at sample savings rates, compared with a 1-year FD at 6.5%',
    ['Balance'] + [f'At {r:g}%' for r in SBR] + ['1-year FD at 6.5%'],
    [[inr(b)] + [inr(b * r / 100) for r in SBR] + [inr(fd(b, 6.5, 1) - b)] for b in BAL],
    f'Banks work out savings interest on your balance at the end of each day and credit it to the account periodically. SBI\'s current savings rate is on {SBI}.'))
    + '<h2 class="h3 mt-4">Make idle savings earn more</h2>' + ul([
        '<b>Keep one to three months of spending</b> in savings for emergencies, and move the rest into an FD or RD.',
        '<b>Auto-sweep:</b> SBI\'s Multi Option Deposit (MOD) moves money above a set balance into FDs and back when you need it. Ask your branch or look in YONO.',
        '<b>Tax:</b> savings interest is taxable; under the old regime 80TTA covers up to ₹10,000 a year (80TTB up to ₹50,000 for 60+).',
        safe])
    + '<p class="lead fs-6">Next: <a href="/sbi-fd-calculator">SBI FD calculator</a> · <a href="/sbi-rd-calculator">SBI RD calculator</a> · '
      '<a class="ng-compare" href="/bank-savings-interest-calculator#sbi">SBI vs 10 other banks</a> · <a href="/money-hub">Family Money Hub (emergency fund and goals)</a>.</p>')

PAGES = {
    'sbi-fd-calculator.html': dict(block=FD, faq=FD_Q, calc='fdCalc', ids=('fd_toti', 'fd_roi', 'fd_idur'),
        amt=('Deposit amount', 1000, 10000000, 1000, 100000), rate=(1, 10, 0.05, 6.5)),
    'sbi-rd-calculator.html': dict(block=RD, faq=RD_Q, calc='RDCalc', ids=('RD_toti', 'RD_roi', 'RD_idur'),
        amt=('Monthly instalment', 100, 200000, 100, 5000), rate=(1, 10, 0.05, 6.5)),
    'sbi-sb-calculator.html': dict(block=SB, faq=SB_Q, calc='sbCalc', ids=('fd_toti', 'fd_roi', 'fd_idur'),
        amt=('Account balance', 1000, 10000000, 1000, 100000), rate=(1, 8, 0.05, 2.5)),
}
NOTE = f'<p class="small text-muted mb-3" id="sbiRateNote">Enter SBI\'s current rate for your tenure from {SBI}. Senior citizens: use the senior-citizen column.</p>'


def lab(n):
    return f'{n:,}' if n < 100000 else inr(n)[1:]


def main():
    for f, c in PAGES.items():
        s = open(f, encoding='utf-8').read()
        a, r, d = c['ids']; fn = c['calc']
        name, lo, hi, st, dv = c['amt']; rlo, rhi, rst, rdv = c['rate']
        # calculator: ranges, defaults, labels, live update (legacy layout only; the v3 layout is page HTML)
        if 'class="ng-calc"' not in s:
            s = re.sub(rf'<input type="range" class="form-range" min="[\d.]+" max="[\d.]+" step="[\d.]+"\s+value="[\d.]+" id="{a}" on\w+="[^"]*">',
                       f'<input type="range" class="form-range" min="{lo}" max="{hi}" step="{st}" value="{dv}" id="{a}" oninput="dispInv();{fn}()">', s)
            s = re.sub(rf'<input type="range" class="form-range" min="[\d.]+" max="[\d.]+" step="[\d.]+" value="[\d.]+"\s+id="{r}" on\w+="[^"]*">',
                       f'<input type="range" class="form-range" min="{rlo}" max="{rhi}" step="{rst}" value="{rdv}" id="{r}" oninput="dispROI();{fn}()">', s)
            s = re.sub(rf'<input type="range" class="form-range" min="1" max="25" step="1" value="5"\s+id="{d}" on\w+="[^"]*">',
                       f'<input type="range" class="form-range" min="1" max="10" step="1" value="5" id="{d}" oninput="dispTime();{fn}()">', s)
            s = re.sub(rf'(<label for="{a}" class="form-label">)[^<]*', rf'\g<1>{name} (₹)', s)
            s = re.sub(rf'(<label for="{r}" class="form-label">)[^<]*', r'\g<1>Interest rate (% a year)', s)
            s = re.sub(rf'(<label for="{d}" class="form-label">)[^<]*', r'\g<1>Period (years)', s)
            s = re.sub(r'(id="inv-disp">)[^<]*', rf'\g<1>{inr(dv)}', s)
            s = re.sub(r'(id="age-disp">)[^<]*', rf'\g<1>{rdv:g}%', s)
            s = re.sub(rf'(id="{a}" oninput="[^"]*">\s*<div class="row">\s*<span class="col">)[^<]*(</span>\s*<span class="text-end col">)[^<]*',
                       rf'\g<1>₹{lab(lo)}\g<2>₹{lab(hi)}', s)
            s = re.sub(rf'(id="{r}" oninput="[^"]*">\s*<div class="row">\s*<span class="col">)[^<]*(</span>\s*<span class="text-end col">)[^<]*',
                       rf'\g<1>{rlo:g}%\g<2>{rhi:g}%', s)
            s = re.sub(rf'(id="{d}" oninput="[^"]*">\s*<div class="row">\s*<span class="col">)[^<]*(</span>\s*<span class="text-end col">)[^<]*',
                       r'\g<1>1\g<2>10', s)
            s = s.replace('document.getElementById("inv-disp").innerHTML = invdisp;', 'document.getElementById("inv-disp").innerHTML = "₹" + (+invdisp).toLocaleString("en-IN");')
            s = s.replace('document.getElementById("age-disp").innerHTML = aged;', 'document.getElementById("age-disp").innerHTML = aged + "%";')
            s = re.sub(r'(let tblVal = "[^\n]*?)" \+ (xtinv|toti|mamnt) \+ "', lambda m: m.group(1) + '" + ngr(' + m.group(2) + ') + "', s)
            while re.search(r'let tblVal = "[^\n]*?" \+ (xtinv|toti|mamnt) \+ "', s):
                s = re.sub(r'(let tblVal = "[^\n]*?)" \+ (xtinv|toti|mamnt) \+ "', lambda m: m.group(1) + '" + ngr(' + m.group(2) + ') + "', s)
            s = re.sub(r'(?:window\.ngChart && window\.ngChart\.destroy\(\); window\.ngChart = )*new Chart\("myChart",',
                       'window.ngChart && window.ngChart.destroy(); window.ngChart = new Chart("myChart",', s)
            if 'function ngr(' not in s:
                s = s.replace(f'        function {fn}() {{', f'        function ngr(x) {{ return "₹" + Math.round(x).toLocaleString("en-IN"); }}\n        document.addEventListener("DOMContentLoaded", function () {{ {fn}(); }});\n        function {fn}() {{', 1)
        if 'id="sbiRateNote"' not in s:
            s = re.sub(r'(<p class="ng-compare alert[^\n]*</p>\n)', lambda m: m.group(1) + ' ' * (32 if 'class="ng-calc"' in s else 24) + NOTE + '\n', s, count=1)
        # content block
        s = re.sub(r'<!-- sbi-deep:(?!faq )[\w-]+ -->.*?<!-- /sbi-deep:[\w-]+ -->\n', '', s, flags=re.S)
        s = s.replace('    <section id="bank-links">', c['block'] + '    <section id="bank-links">', 1)
        # FAQ structured data
        ents = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in c['faq']]
        if 'FAQPage' not in s or 'sbi-deep-faq' in s:
            s = re.sub(r'\s*<script type="application/ld\+json" id="sbi-deep-faq">.*?</script>', '', s, flags=re.S)
            ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': ents}, ensure_ascii=False, indent=2)
            s = s.replace('</head>', f'    <script type="application/ld+json" id="sbi-deep-faq">\n{ld}\n    </script>\n</head>', 1)
        else:  # page already has a visible FAQ section + FAQPage: add questions there; sync-faq-schema --fix rebuilds the markup
            s = re.sub(r'\n*<!-- sbi-deep:faq -->.*?<!-- /sbi-deep:faq -->\n', '', s, flags=re.S)
            i = s.index('id="faqs"')
            k = s.index('\n                </div>\n            </div>\n        </div>\n    </section>', i)
            s = s[:k] + '\n<!-- sbi-deep:faq -->\n' + faq_html(c['faq']) + '<!-- /sbi-deep:faq -->\n' + s[k:]
        s = re.sub(r'"dateModified": "[^"]*"', '"dateModified": "2026-12-27T10:00:00+05:30"', s, count=1)
        open(f, 'w', encoding='utf-8').write(s)
        print(f, 'ok', s.count('ngr('), 'formatted values')


if __name__ == '__main__':
    main()
