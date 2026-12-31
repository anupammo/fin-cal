"""Deeper FD / RD / savings pages for PNB, Bank of Baroda, Bank of India and Union Bank of India (English).

Same idea as sbi_deep.py: no single "current bank rate" is printed (rates change often and we can't check the banks'
sites from the build machine). The visitor types the rate from the bank's own website, and the tables show results
across a range of rates. Only generic, long-standing rules are quoted, each phrased so a reader checks with the bank.

Idempotent: blocks sit between <!-- bank-deep:* --> markers; calculator fixes check before replacing.
Pages that already have a visible FAQ get the new questions there, then sync-faq-schema.py --fix rebuilds the markup
(this script runs it). Pages without FAQ markup get a FAQPage block for the questions in the guide.

  python3 tools/page-generator/bank_deep.py
"""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sbi_deep import TD5, RATES, YRS, inr, fd, rd, card, faq_html, ul, lab  # noqa: E402  (sbi_deep chdirs to the repo root)

BANKS = {
    'pnb': dict(full='Punjab National Bank (PNB)', short='PNB', url='https://www.pnbindia.in/'),
    'bob': dict(full='Bank of Baroda (BOB)', short='Bank of Baroda', url='https://www.bankofbaroda.in/'),
    'boi': dict(full='Bank of India (BOI)', short='Bank of India', url='https://bankofindia.co.in/'),
    'ubi': dict(full='Union Bank of India', short='Union Bank', url='https://www.unionbankofindia.co.in/'),
}
DATE = '2026-12-27T10:00:00+05:30'


def section(sid, inner):
    return f'''<!-- bank-deep:{sid} -->
    <section class="my-5" id="{sid}">
        <div class="container"><div class="row"><div class="col-12">
{inner}
        </div></div></div>
    </section>
<!-- /bank-deep:{sid} -->
'''


def table(cap, head, rows, note, hide=(2,)):
    """sbi_deep.table, but hide can name several columns: the 6-column maturity tables need two hidden to fit 390px."""
    hc = lambda i: ' class="d-none d-sm-table-cell"' if i in hide else ''
    th = ''.join(f'<th scope="col"{hc(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join((f'<th scope="row" class="text-nowrap">{c}</th>' if i == 0 else f'<td{hc(i)}>{c}</td>') for i, c in enumerate(r)) + '</tr>' for r in rows)
    return (f'<p class="small text-muted mb-1">{cap}</p><div class="table-responsive"><table class="table table-sm lead fs-6 align-middle">'
            f'<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div><p class="small text-muted">{note}</p>')


yh = ['Rate'] + [f'{y} year{"s" if y > 1 else ""}' for y in YRS]


def content(key, prod, with_faq):
    """Return (guide block html, FAQ list) for one bank and product ('fd', 'rd' or 'sb')."""
    b = BANKS[key]; B = b['short']; F = b['full']
    site = f'<a href="{b["url"]}" rel="noopener" target="_blank">{B}\'s website</a>'
    tax = (f'<b>Tax:</b> interest is added to your income and taxed at your slab rate. {B} cuts TDS when a year\'s interest at the bank '
           'crosses ₹50,000 (₹1 lakh for senior citizens); if your total income is below the taxable limit, give Form 15G (15H if 60+).')
    safe = '<b>Safety:</b> deposits are insured by DICGC up to ₹5 lakh per depositor per bank, savings and deposits together.'
    faq_block = lambda title, qa: (f'<h2 class="h3 mt-4">{title}</h2>\n' + faq_html(qa)) if with_faq else ''

    if prod == 'fd':
        qa = [
            (f'How much will I get on a ₹1 lakh {B} FD for 5 years?',
             f'It depends on the rate on the day you open it. At 6.5% a year you get about {inr(fd(1e5, 6.5, 5))}; at 7% about {inr(fd(1e5, 7, 5))} '
             f'(interest compounded every quarter). Enter {B}\'s current rate in the calculator above for your exact figure.'),
            (f'Do senior citizens get a higher FD rate at {B}?',
             f'Usually yes. Banks normally pay customers aged 60 and above extra interest, often about 0.50% a year. Check the senior-citizen rates on {B}\'s website.'),
            (f'Can I break a {B} FD before maturity?',
             f'Normal FDs can usually be closed early, at a lower rate than you were promised. The 5-year tax-saver FD can\'t be broken. Ask {B} for its current rule.'),
            (f'Is TDS cut on {B} FD interest?',
             f'Yes, once your interest from {B} in a financial year crosses ₹50,000 (₹1 lakh for senior citizens). Submit Form 15G or 15H if your income is below the taxable limit.'),
        ]
        block = section(f'{key}-fd-guide', card(f'{B} FD maturity on ₹1 lakh at different rates', table(
            'Maturity value of ₹1,00,000, interest compounded quarterly',
            yh, [[f'{r:g}%'] + [inr(fd(1e5, r, y)) for y in YRS] for r in RATES],
            f'Find {B}\'s rate for your tenure on {site} (Interest rates section), then read across. For ₹5 lakh, multiply by 5.', hide=(2, 3)))
            + f'<h2 class="h3 mt-4">{F} FD: rules worth knowing</h2>' + ul([
                '<b>Tenure:</b> up to 10 years. The rate is fixed for the whole term on the day you open the FD.',
                f'<b>Senior citizens (60+):</b> usually get extra interest on top of the normal rate, often about 0.50%. Check {B}\'s rate list.',
                '<b>Payout:</b> take interest every month or quarter, or let it compound and collect it all at maturity (the calculator assumes this).',
                '<b>Tax-saver FD:</b> a 5-year FD that qualifies for the Section 80C deduction up to ₹1.5 lakh a year under the old tax regime; it can\'t be broken early.',
                tax, safe])
            + f'<h2 class="h3 mt-4">{B} FD or Post Office Time Deposit?</h2>'
            + f'<p class="lead fs-6">The Post Office 5-year Time Deposit pays {TD5:g}% this quarter, is backed by the Government of India with no ₹5 lakh cap, and also qualifies for 80C. '
              f'A bank FD lets you pick any tenure and a monthly payout. Compare: <a href="/post-office-time-deposit-td-calculator">Post Office TD calculator</a> · '
              f'<a class="ng-compare" href="/bank-fd-calculator#{key}">{B} vs 10 other banks</a> · <a href="/senior-citizens-savings-scheme-scss-calculator">SCSS for 60+</a>.</p>'
            + faq_block(f'{B} FD questions', qa))
    elif prod == 'rd':
        qa = [
            (f'How much will I get if I put ₹5,000 a month in a {B} RD for 5 years?',
             f'You deposit ₹3,00,000. At 6.5% a year you get about {inr(rd(5000, 6.5, 5))}; at 7% about {inr(rd(5000, 7, 5))}. Enter {B}\'s current rate above for your figure.'),
            (f'Is the {B} RD rate the same as its FD rate?',
             f'Banks usually pay the FD rate for the same tenure on recurring deposits, with the extra for senior citizens. Check {B}\'s rate list for the tenure you pick.'),
            (f'Is TDS cut on {B} RD interest?',
             f'Yes. RD interest is added to your FD interest at {B} for the TDS limit (₹50,000 a year, ₹1 lakh for senior citizens). Form 15G or 15H stops it if your income is below the taxable limit.'),
        ]
        block = section(f'{key}-rd-guide', card(f'{B} RD maturity on ₹5,000 a month at different rates', table(
            'Maturity value of ₹5,000 a month, interest compounded quarterly',
            yh, [[f'{r:g}%'] + [inr(rd(5000, r, y)) for y in YRS] for r in RATES],
            f'You deposit ₹60,000 a year. Find {B}\'s rate for your tenure on {site} (Interest rates section). For ₹10,000 a month, double the figure; for ₹1,000, divide by 5.', hide=(2, 3)))
            + f'<h2 class="h3 mt-4">{F} RD: rules worth knowing</h2>' + ul([
                '<b>Tenure:</b> up to 10 years, in months. The rate is fixed on the day you open the RD.',
                f'<b>Instalments:</b> pay the same amount every month; set up auto-debit from your {B} account so you don\'t miss one (late instalments can attract a penalty).',
                f'<b>Senior citizens (60+):</b> usually get extra interest, as on FDs, often about 0.50%. Check {B}\'s rate list.',
                f'<b>No part-withdrawals:</b> you can\'t take out part of an RD, but you can usually close it early at a lower rate. Ask {B} for its rule.',
                tax, safe])
            + f'<h2 class="h3 mt-4">{B} RD or Post Office RD?</h2>'
            + '<p class="lead fs-6">The Post Office RD is fixed at 5 years and backed by the Government of India; a bank RD lets you choose the tenure and usually gives senior citizens a higher rate. '
              f'Compare: <a href="/post-office-rd-calculator">Post Office RD calculator</a> · <a class="ng-compare" href="/bank-rd-calculator#{key}">{B} vs 10 other banks</a> · '
              f'<a href="/{key}-fd-calculator">{B} FD calculator</a>.</p>'
            + faq_block(f'{B} RD questions', qa))
    else:
        BAL = (25000, 50000, 100000, 200000, 500000, 1000000)
        SBR = (2.5, 2.7, 3.0)
        qa = [
            (f'How much interest will I get on ₹1 lakh in a {B} savings account?',
             f'At 2.5% a year, about ₹2,500 a year (roughly ₹208 a month); at 3%, about ₹3,000. Check {B}\'s current savings rate on its website. '
             f'The same ₹1 lakh in a 1-year FD at 6.5% earns about {inr(fd(1e5, 6.5, 1) - 1e5)}.'),
            (f'Is interest on a {B} savings account taxable?',
             'Yes, but under the old tax regime Section 80TTA lets you deduct up to ₹10,000 a year of savings interest (80TTB allows ₹50,000 of savings and deposit interest for senior citizens). No TDS is cut on savings interest.'),
        ]
        block = section(f'{key}-sb-guide', card(f'Yearly interest on a {B} savings balance', table(
            'Yearly interest by balance, at sample savings rates, compared with a 1-year FD at 6.5%',
            ['Balance'] + [f'At {r:g}%' for r in SBR] + ['1-year FD at 6.5%'],
            [[inr(x)] + [inr(x * r / 100) for r in SBR] + [inr(fd(x, 6.5, 1) - x)] for x in BAL],
            f'Banks work out savings interest on your balance at the end of each day and credit it to the account periodically. {B}\'s current savings rate is on {site} (Interest rates section).'))
            + '<h2 class="h3 mt-4">Make idle savings earn more</h2>' + ul([
                '<b>Keep one to three months of spending</b> in savings for emergencies, and move the rest into an FD or RD.',
                f'<b>Auto-sweep:</b> many banks can move money above a set balance into an FD and back when you need it. Ask {B} whether your account offers this.',
                '<b>Tax:</b> savings interest is taxable; under the old regime 80TTA covers up to ₹10,000 a year (80TTB up to ₹50,000 for 60+).',
                safe])
            + f'<p class="lead fs-6">Next: <a href="/{key}-fd-calculator">{B} FD calculator</a> · <a href="/{key}-rd-calculator">{B} RD calculator</a> · '
              f'<a class="ng-compare" href="/bank-savings-interest-calculator#{key}">{B} vs 10 other banks</a> · <a href="/money-hub">Family Money Hub (emergency fund and goals)</a>.</p>'
            + faq_block(f'{B} savings questions', qa))
    return block, qa


CALC = {  # product: calculator function, amount slider (label, min, max, step, default), rate slider (min, max, step, default), default years
    'fd': dict(calc='fdCalc', amt=('Deposit amount', 1000, 10000000, 1000, 100000), rate=(1, 10, 0.05, 6.5), yrs=5),
    'rd': dict(calc='fdCalc', amt=('Monthly instalment', 100, 200000, 100, 5000), rate=(1, 10, 0.05, 6.5), yrs=5),
    'sb': dict(calc='sbCalc', amt=('Account balance', 1000, 10000000, 1000, 100000), rate=(1, 8, 0.05, 2.5), yrs=1),
}
IDS = ('fd_toti', 'fd_roi', 'fd_idur')


def slider(s, sid, attrs, oninput, problems):
    pat = rf'<input type="range" class="form-range"[^>]*?\bid="{sid}"[^>]*>'
    if not re.search(pat, s):
        problems.append(f'slider #{sid} not found')
    return re.sub(pat, f'<input type="range" class="form-range" {attrs} id="{sid}" oninput="{oninput}">', s, count=1)


def ends(s, sid, lo, hi):
    return re.sub(rf'(id="{sid}" oninput="[^"]*">\s*<div class="row">\s*<span class="col">)[^<]*(</span>\s*<span class="text-end col">)[^<]*',
                  lambda m: m.group(1) + lo + m.group(2) + hi, s, count=1)


def apply(f, key, prod):
    s = open(f, encoding='utf-8').read()
    orig = s
    problems = []
    c = CALC[prod]; fn = c['calc']; a, r, d = IDS
    name, lo, hi, st, dv = c['amt']; rlo, rhi, rst, rdv = c['rate']; yd = c['yrs']
    if 'class="ng-calc"' in s:
        pass  # v3 layout (number box + slider, .ng-kpi tiles, .ng-bar) is page HTML now; the legacy fixes below don't apply
    elif not re.search(rf'^        function {fn}\(\) \{{', s, re.M):
        problems.append(f'function {fn}() not found; calculator left alone')
    else:
        s = slider(s, a, f'min="{lo}" max="{hi}" step="{st}" value="{dv}"', f'dispInv();{fn}()', problems)
        s = slider(s, r, f'min="{rlo}" max="{rhi}" step="{rst}" value="{rdv}"', f'dispROI();{fn}()', problems)
        s = slider(s, d, f'min="1" max="10" step="1" value="{yd}"', f'dispTime();{fn}()', problems)
        s = re.sub(rf'(<label for="{a}" class="form-label">)[^<]*', lambda m: m.group(1) + f'{name} (₹)', s)
        s = re.sub(rf'(<label for="{r}" class="form-label">)[^<]*', lambda m: m.group(1) + 'Interest rate (% a year)', s)
        s = re.sub(rf'(<label for="{d}" class="form-label">)[^<]*', lambda m: m.group(1) + 'Period (years)', s)
        s = re.sub(r'(id="inv-disp">)[^<]*', lambda m: m.group(1) + inr(dv), s)
        s = re.sub(r'(id="age-disp">)[^<]*', lambda m: m.group(1) + f'{rdv:g}%', s)
        s = re.sub(r'(id="dur-disp">)[^<]*', lambda m: m.group(1) + str(yd), s)
        s = ends(s, a, f'₹{lab(lo)}', f'₹{lab(hi)}')
        s = ends(s, r, f'{rlo:g}%', f'{rhi:g}%')
        s = ends(s, d, '1', '10')
        s = s.replace('document.getElementById("inv-disp").innerHTML = invdisp;', 'document.getElementById("inv-disp").innerHTML = "₹" + (+invdisp).toLocaleString("en-IN");')
        s = s.replace('document.getElementById("age-disp").innerHTML = aged;', 'document.getElementById("age-disp").innerHTML = aged + "%";')
        if prod == 'rd':  # legacy RD code counted only one year of instalments as "Total Investment"
            s = re.sub(r'fdtoti \* 12\b(?! \* fdidur)', 'fdtoti * 12 * fdidur', s)
        tv = r'(let tblVal = "[^\n]*?)" \+ (xtinv|xtint|toti|mamnt) \+ "'
        while re.search(tv, s):
            s = re.sub(tv, lambda m: m.group(1) + '" + ngr(' + m.group(2) + ') + "', s)
        if 'ngr(' not in s.split('let tblVal', 1)[-1].split('\n', 1)[0]:
            problems.append('result table values not formatted')
        s = re.sub(r'(?:window\.ngChart && window\.ngChart\.destroy\(\); window\.ngChart = )*new Chart\("myChart",',
                   'window.ngChart && window.ngChart.destroy(); window.ngChart = new Chart("myChart",', s)
        if 'function ngr(' not in s:
            s = re.sub(rf'^        function {fn}\(\) \{{', lambda m: f'        function ngr(x) {{ return "₹" + Math.round(x).toLocaleString("en-IN"); }}\n'
                       f'        document.addEventListener("DOMContentLoaded", function () {{ {fn}(); }});\n' + m.group(0), s, count=1, flags=re.M)
    b = BANKS[key]
    note = (f'<p class="small text-muted mb-3" id="bankRateNote">Enter {b["short"]}\'s current rate for your tenure from '
            f'<a href="{b["url"]}" rel="noopener" target="_blank">{b["short"]}\'s website</a> (Interest rates section).'
            + (' Senior citizens: use the senior-citizen rate.' if prod != 'sb' else '') + '</p>')
    s = re.sub(r'[ \t]*<p class="small text-muted mb-3(?: px-5)?" id="bankRateNote">.*?</p>\n', '', s)
    s, n = re.subn(r'(<p class="ng-compare alert[^\n]*</p>\n)', lambda m: m.group(1) + ' ' * (32 if 'class="ng-calc"' in s else 24) + note + '\n', s, count=1)
    if not n:
        problems.append('compare note not found; rate note not added')

    # FAQ mode: a visible FAQ section + FAQPage markup -> add questions there; otherwise a FAQPage block for the guide's questions
    s = re.sub(r'(<section class="mt-5")(>\s*<div class="container">\s*<div class="row">\s*<div class="col-12">\s*<h2 class="h4 mb-3">FAQ - Frequently asked questions</h2>)',
               r'\1 id="faqs"\2', s, count=1)
    visible = 'FAQPage' in s and 'id="bank-deep-faq"' not in s and 'id="faqs"' in s
    block, qa = content(key, prod, with_faq=not visible)
    s = re.sub(r'<!-- bank-deep:(?!faq )[\w-]+ -->.*?<!-- /bank-deep:[\w-]+ -->\n', '', s, flags=re.S)
    if '    <section id="bank-links">' not in s:
        problems.append('bank-links section not found; guide not added')
    s = s.replace('    <section id="bank-links">', block + '    <section id="bank-links">', 1)
    if visible:
        s = re.sub(r'\n*<!-- bank-deep:faq -->.*?<!-- /bank-deep:faq -->\n', '', s, flags=re.S)
        i = s.index('id="faqs"')
        k = s.index('\n                </div>\n            </div>\n        </div>', i)
        assert k < s.index('</section>', i), f + ': FAQ section end not found'
        s = s[:k] + '\n<!-- bank-deep:faq -->\n' + faq_html(qa) + '<!-- /bank-deep:faq -->\n' + s[k:]
    else:
        if 'FAQPage' in s and 'id="bank-deep-faq"' not in s:
            problems.append('FAQPage markup but no visible FAQ section; FAQ left alone')
        else:
            s = re.sub(r'\s*<script type="application/ld\+json" id="bank-deep-faq">.*?</script>', '', s, flags=re.S)
            ents = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', x)}} for q, x in qa]
            ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': ents}, ensure_ascii=False, indent=2)
            s = s.replace('</head>', f'    <script type="application/ld+json" id="bank-deep-faq">\n{ld}\n    </script>\n</head>', 1)
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{DATE}"', s, count=1)
    if s != orig:
        open(f, 'w', encoding='utf-8').write(s)
    return visible, problems, s.count('ngr(')


def main():
    fix = []
    for key in BANKS:
        for prod in ('fd', 'rd', 'sb'):
            f = f'{key}-{prod}-calculator.html'
            if not os.path.exists(f):
                print(f, 'MISSING'); continue
            visible, problems, n = apply(f, key, prod)
            if visible:
                fix.append(f)
            print(f, 'ok' if not problems else 'PROBLEMS: ' + '; '.join(problems), f'| {n} ngr() | FAQ', 'visible section' if visible else 'JSON-LD block')
    if fix:
        subprocess.run([sys.executable, 'tools/sync-faq-schema.py', '--fix'] + fix, check=True)


if __name__ == '__main__':
    main()
