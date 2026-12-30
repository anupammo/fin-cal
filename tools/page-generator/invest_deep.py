"""Deeper SIP, step-up SIP, lumpsum, SWP, CAGR and XIRR pages (English): worked tables, how to read the result,
comparisons, cross-links, FAQs and fixes to wrong or stale text.

Every number is computed here with the same method as the page's own calculator script:
  SIP      instalment at the start of each month, monthly rate = yearly return / 12      (fdCalc)
  Step-up  same as SIP; the instalment rises by the step-up % after every 12 instalments (grow)
  Lumpsum  compounded once a year: P x (1 + r)^years                                     (resultLumpsum)
  SWP      monthly rate = (1 + r)^(1/12) - 1, withdrawal at the end of each month        (resultSWP)
  CAGR     (final / initial)^(1 / years) - 1                                              (calc)
  XIRR     dated cash flows, 365-day year                                                 (xirr)
Returns are assumptions, not market facts, and every table says so.

Page types: SIP, lumpsum and SWP are legacy static HTML. Step-up, CAGR and XIRR are built by p_stepup.py, p_cagr.py
and p_xirr.py (build.py); re-run this script after rebuilding them.

Idempotent: blocks sit between <!-- inv-deep:* --> markers and are replaced on every run; text fixes check before
replacing. The script ends by running tools/sync-faq-schema.py --fix on the legacy pages, and rebuilds the generated
pages' FAQPage JSON-LD from their visible FAQ itself (their <h3>/<p> FAQ markup is not read by sync-faq-schema).
"""
import html, json, os, re, subprocess, sys
from datetime import date

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

SIP_F = 'systematic-investment-plan-sip-return-calculator.html'
STEP_F = 'step-up-sip-calculator.html'
LUMP_F = 'lumpsum-calculator-online.html'
SWP_F = 'swp-calculator-online.html'
CAGR_F = 'cagr-calculator.html'
XIRR_F = 'xirr-calculator.html'
LEGACY = (SIP_F, LUMP_F, SWP_F)
MODIFIED = '2026-12-30T10:00:00+05:30'


# ---------------------------------------------------------------- formatting
def inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


def short(n):
    if n >= 1e7:
        return f'₹{n / 1e7:.2f} crore'
    if n >= 1e5:
        return f'₹{n / 1e5:.2f} lakh'
    return inr(n)


def lakh(n):
    if n < 1e5:
        return inr(n)
    return f'₹{n / 1e5:g} lakh'


def pct(x, d=2):
    return f'{x * 100:.{d}f}%'


# ---------------------------------------------------------------- the calculators' own maths
def sip(p, r, y):
    i, v = r / 1200, 0.0
    for _ in range(y * 12):
        v += p; v += v * i
    return round(v)


def stepup(p, step, r, y):
    i, v, inv, last = r / 1200, 0.0, 0.0, p
    for _ in range(y):
        for _ in range(12):
            v = (v + p) * (1 + i); inv += p
        last = p; p *= 1 + step / 100
    return v, inv, last


def lump(p, r, y):
    return round(p * (1 + r / 100) ** y)


def swp_rate(r):
    return (1 + r / 100) ** (1 / 12) - 1


def swp_payout(c, r, y):
    i, n = swp_rate(r), y * 12
    return c * i / (1 - (1 + i) ** -n)


def swp_run(c, r, w, cap=1200):
    """Month-by-month: grow, then withdraw at the end of the month. Returns (full withdrawals made, balance after 240)."""
    i, b, m, b240 = swp_rate(r), c, 0, None
    while m < cap:
        b *= 1 + i
        if b < w:
            break
        b -= w; m += 1
        if m == 240:
            b240 = b
    return m, b240


def cagr(pv, fv, n):
    return (fv / pv) ** (1 / n) - 1


def xirr(flows):
    t0 = flows[0][0]
    npv = lambda r: sum(a / (1 + r) ** ((d - t0).days / 365) for d, a in flows)
    lo, hi = -0.9999, 10.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if npv(lo) * npv(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def yrs_mo(m):
    y, mo = divmod(m, 12)
    return f'{y} years' + (f' {mo} months' if mo else '')


# ---------------------------------------------------------------- shared HTML pieces
ASSUMED = '<b>Returns here are assumed, not guaranteed.</b> Mutual fund values rise and fall; no fund earns the same return every month.'
TAX = ('<b>Tax on equity mutual fund gains</b> (from 23 July 2024): units held more than 12 months — long-term gains above ₹1.25 lakh a year '
       'are taxed at 12.5%; units held 12 months or less — short-term gains are taxed at 20%. Each SIP instalment counts as a separate purchase '
       'with its own 12-month clock. Work out your tax with the <a href="/capital-gain-tax-calculator">capital gains tax calculator</a>.')
TAX_TEXT = ('For equity mutual funds (from 23 July 2024): gains on units held more than 12 months are long-term and taxed at 12.5% on the '
            'part above ₹1.25 lakh a year; gains on units held 12 months or less are short-term and taxed at 20%.')

LINKS = [
    ('/systematic-investment-plan-sip-return-calculator', 'SIP calculator', SIP_F),
    ('/step-up-sip-calculator', 'Step-up SIP calculator', STEP_F),
    ('/lumpsum-calculator-online', 'Lumpsum calculator', LUMP_F),
    ('/swp-calculator-online', 'SWP calculator', SWP_F),
    ('/cagr-calculator', 'CAGR calculator', CAGR_F),
    ('/xirr-calculator', 'XIRR calculator', XIRR_F),
    ('/goal-sip-calculator', 'Goal SIP calculator (SIP needed for a target)', None),
    ('/sip-mutual-fund-calculators', 'All SIP and mutual fund calculators', None),
]


def related(me, cls='lead fs-6'):
    items = ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t, f in LINKS if f != me)
    return f'<ul class="{cls}">{items}</ul>' if cls else f'<ul>{items}</ul>'


def table(head, rows, hide=(), cls='table table-sm small align-middle mb-1'):
    hc = lambda i: ' class="d-none d-sm-table-cell"' if i in hide else ''
    th = ''.join(f'<th scope="col"{hc(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td{hc(i)}>{c}</td>')
                                  for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="table-responsive"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ul(items, cls='lead fs-6'):
    return (f'<ul class="{cls}">' if cls else '<ul>') + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def card(h, body, tag='h2', hc='h3'):
    return (f'                    <div class="card shadow border-0 my-4"><div class="card-body px-3 px-md-5">\n'
            f'                        <{tag} class="{hc} my-3">{h}</{tag}>\n{body}\n'
            f'                    </div></div>\n')


def legacy_section(tag, sid, cards):
    return (f'<!-- inv-deep:{tag} -->\n    <section class="my-5" id="{sid}">\n        <div class="container">\n'
            f'            <div class="row">\n                <div class="col-12">\n{cards}'
            f'                </div>\n            </div>\n        </div>\n    </section>\n<!-- /inv-deep:{tag} -->\n')


def gen_block(tag, parts):
    """Generated pages: plain headings inside the existing .ng-content column."""
    return f'<!-- inv-deep:{tag} -->\n' + ''.join(f'                    {p}\n' for p in parts) + f'<!-- /inv-deep:{tag} -->\n'


# SIP vs lumpsum, same ₹6 lakh over 10 years at an assumed 12% (each calculator's own method)
SVL_SIP, SVL_LUMP = sip(5000, 12, 10), lump(600000, 12, 10)


def sip_vs_lump(hc='h3'):
    rows = [
        ('How you invest', 'A fixed amount every month', 'All the money on one day'),
        ('Example: ₹6 lakh over 10 years, assumed 12%',
         f'₹5,000 a month → about <b>{short(SVL_SIP)}</b>', f'₹6 lakh on day one → about <b>{short(SVL_LUMP)}</b>'),
        ('Why the gap', 'Later instalments are invested for less time', 'Every rupee is invested for the full 10 years'),
        ('Timing risk', 'Spread out: you buy at many prices', 'All at one price; a fall soon after hurts the whole amount'),
        ('Suits', 'Monthly income, such as a salary', 'Money you already have: a bonus, maturity proceeds, a sale'),
    ]
    t = table(['', 'SIP', 'Lumpsum'], rows, cls='table table-sm small align-middle mb-1 table-bordered')
    note = (f'<p class="small text-muted mb-0">Assumed 12% a year, not guaranteed. SIP figure: <a href="/systematic-investment-plan-sip-return-calculator">SIP calculator</a> '
            f'method (instalment at the start of each month, 1% a month). Lumpsum figure: <a href="/lumpsum-calculator-online">lumpsum calculator</a> method '
            '(compounded once a year). Lumpsum comes out ahead only if the market actually delivers that return from day one; it can just as easily fall first. '
            'If you have a lump sum but worry about timing, you can move it into equity funds in parts over a few months.</p>')
    return f'<{hc} class="h4 mt-4">SIP vs lumpsum</{hc}>\n' + t + note


# ================================================================= SIP
SIP_AMTS, SIP_YRS, SIP_R = (2000, 5000, 10000, 25000), (10, 15, 20), 12
sip_rows = [(f'{inr(p)}', *[f'{short(sip(p, SIP_R, y))}<br><span class="text-muted">on {short(p * 12 * y)}</span>' for y in SIP_YRS])
            for p in SIP_AMTS]
SIP_A = legacy_section('a', 'sip-table', card(
    f'SIP returns table: what a monthly SIP can grow to at an assumed {SIP_R}%',
    f'<p class="lead fs-6">Value at the end of each period, and the total you put in underneath. {ASSUMED}</p>\n'
    + table(['Monthly SIP', '10 years', '15 years', '20 years'], sip_rows)
    + f'<p class="small text-muted">Same method as the calculator above: each instalment is invested at the start of the month and grows at {SIP_R}% ÷ 12 = 1% a month. '
      f'Example: set ₹5,000, {SIP_R}% and 20 years and the calculator shows a maturity value of {inr(sip(5000, SIP_R, 20))} on {inr(5000 * 240)} invested. '
      f'At an assumed 10% the same SIP gives about {short(sip(5000, 10, 20))}.</p>')
    + card('How to read the SIP result', ul([
        '<b>Total Investment</b> is your monthly amount × the number of months. It is the only figure on the page that is certain.',
        '<b>Estimated returns</b> is the maturity value minus what you put in. It depends entirely on the return you assume.',
        '<b>Maturity Value</b> is what the SIP would be worth if the fund earned the assumed return every single month. Real funds move up and down, '
        'so your statement will show a different number on any given day, and it can be lower than what you invested.',
        'The rate slider is an <b>expected yearly return</b>, not a bank interest rate. Try more than one, say 8%, 10% and 12%, and plan with the lower ones.',
        f'Money in 20 years buys less than today. Check what your target is worth in today\'s rupees with the <a href="/inflation-calculator-india">inflation calculator</a>.',
        'To measure how your real SIP has done, use your statement\'s XIRR or the <a href="/xirr-calculator">XIRR calculator</a>, not CAGR.',
    ]) + f'<p class="lead fs-6 mb-0">{TAX}</p>')
    + card('SIP vs lumpsum, and other SIP calculators', sip_vs_lump()
           + '<p class="lead fs-6 mt-3 mb-2">Want a figure the other way round — how much SIP you need for a target? Use the goal SIP calculator. More tools:</p>\n'
           + related(SIP_F)))

SIP_FAQ = [
    ('Q9: How much will a ₹5,000 monthly SIP become in 20 years?',
     f'At an assumed 12% a year, about {short(sip(5000, 12, 20))} ({inr(sip(5000, 12, 20))}) on {inr(5000 * 240)} invested; at an assumed 10%, about '
     f'{short(sip(5000, 10, 20))}. These use this calculator\'s method (each instalment at the start of the month). Returns are assumed, not guaranteed.'),
    ('Q10: Why is my mutual fund statement different from the SIP calculator?',
     'The calculator assumes the same return every month. A real fund\'s NAV rises and falls, so the actual value on any date differs from the estimate. '
     'Your statement\'s XIRR shows the return you really earned; you can check it with the <a href="/xirr-calculator">XIRR calculator</a>.'),
    ('Q11: How are SIP gains taxed?',
     f'Each instalment is treated as a separate purchase when you sell. {TAX_TEXT} Use the <a href="/capital-gain-tax-calculator">capital gains tax calculator</a> for your figure.'),
]

SIP_FIX = [
    ('<label for="fd_toti" class="form-label">Interest Rate</label>', '<label for="fd_roi" class="form-label">Expected return (% a year)</label>'),
    ('let roi = parseInt(document.getElementById("fd_roi").value);', 'let roi = parseFloat(document.getElementById("fd_roi").value);'),
    ("<tr><td>Total Interest</td><th class='text-end' id='interest-earned'>", "<tr><td>Estimated returns</td><th class='text-end' id='interest-earned'>"),
    ('var xValues = ["Total Investment", "Total Interest"];', 'var xValues = ["Total Investment", "Estimated returns"];'),
]
SIP_RE_FIX = [
    # "How does it work" paragraph talked about a "Post Office SIP calculator" and MIS schemes.
    (r'<p class="lead fs-6">The Post Office SIP Calculator is designed to be user-friendly.*?experience the benefits for yourself!\s*</p>',
     '<p class="lead fs-6">You enter three things: the amount you invest every month, the yearly return you expect and the number of years. '
     'The calculator assumes each instalment goes in at the start of the month and grows at the yearly return ÷ 12 every month, '
     'which is the same as the formula <b>FV = P × [(1 + i)<sup>n</sup> − 1] ÷ i × (1 + i)</b>, where P is the monthly SIP, i the monthly rate and n the number of months. '
     'It then shows what you put in, the estimated gain and the maturity value. The return is your assumption: mutual funds do not pay a fixed rate, '
     'so treat the result as an estimate, not a promise. See the worked table above for common amounts.</p>'),
    (r'<h2 class="h3 mb-3">Free SIP Calculator Conclusion:</h2>\s*<p class="lead fs-6">Are you looking to optimize the performance of your post office\?.*?for your\s*post office!\s*</p>',
     '<h2 class="h3 mb-3">In short</h2>\n                    <p class="lead fs-6">A SIP calculator turns a monthly amount, an assumed return and a time period into an '
     'estimated maturity value. It is useful for seeing how much time and the size of the instalment matter. It cannot tell you what a fund will actually '
     'earn. To plan backwards from a target, use the <a href="/goal-sip-calculator">goal SIP calculator</a>; to raise your SIP every year, try the '
     '<a href="/step-up-sip-calculator">step-up SIP calculator</a>.</p>'),
    (r'Equity Linked Savings Schemes \(ELSS\) offer tax benefits under Section 80C of\s*the Income Tax Act\.',
     'Equity Linked Savings Schemes (ELSS) offer a deduction under Section 80C of the Income Tax Act, but only if you file under the old tax regime; '
     'the new regime, which is the default, gives no 80C deduction. ELSS units are locked in for 3 years.'),
]

# ================================================================= Step-up
ST_P, ST_R, ST_Y = 5000, 12, 20
st = {s: stepup(ST_P, s, ST_R, ST_Y) for s in (0, 5, 10, 15)}
st_rows = [(f'{s}%' if s else '0% (regular SIP)', short(v), short(inv), short(v - inv), inr(last)) for s, (v, inv, last) in st.items()]
flat_match = st[10][0] / (st[0][0] / ST_P)
ten = stepup(10000, 10, 12, 15)[0], stepup(10000, 0, 12, 15)[0]
STEP_A = gen_block('a', [
    f'<h2>Step-up SIP table: ₹5,000 a month for {ST_Y} years at an assumed {ST_R}%</h2>',
    f'<p>{ASSUMED} Each row raises the SIP by the step-up % once a year, after every 12 instalments, exactly as the calculator above does.</p>',
    table(['Yearly step-up', 'Value after 20 years', 'Total invested', 'Gain', 'SIP in year 20'], st_rows, hide=(3, 4)),
    f'<p class="small text-muted">Check a row: set ₹5,000, 10% step-up, {ST_R}% and {ST_Y} years above and the maturity value is {inr(st[10][0])} on {inr(st[10][1])} invested. '
    f'To reach the same {short(st[10][0])} with a flat SIP you would need about {inr(round(flat_match, -1))} a month from day one.</p>',
    '<h2>How to read the step-up result</h2>',
    ul([
        '<b>Maturity value</b>: what the SIP would be worth if the fund earned the assumed return every month. Real returns vary.',
        '<b>Total invested</b>: the sum of all your instalments, including the step-ups. This part is certain; the gain is not.',
        '<b>Estimated gains</b>: maturity value minus total invested.',
        '<b>The line below the bar</b> compares your step-up SIP with the same starting SIP kept flat, so you can see what the yearly increase adds.',
        f'<b>Year-by-year growth</b> shows the SIP you would pay each year. A 15% step-up takes ₹5,000 to {inr(st[15][2])} a month by year 20 — check that you can afford the later years.',
    ], cls=''),
    '<h2>Step-up SIP vs regular SIP vs lumpsum</h2>',
    f'<p>A regular SIP keeps the amount fixed (<a href="/systematic-investment-plan-sip-return-calculator">SIP calculator</a>). A step-up SIP raises it as your income grows, '
    f'so more money goes in while there is still time to compound: at an assumed 12%, a 10% step-up turns ₹5,000 a month into about {short(st[10][0])} in 20 years against '
    f'{short(st[0][0])} for the flat SIP. A <a href="/lumpsum-calculator-online">lumpsum</a> suits money you already have. To start from a target amount instead, use the '
    '<a href="/goal-sip-calculator">goal SIP calculator</a>.</p>',
    f'<p class="small">{TAX}</p>',
    '<h2>Related calculators</h2>',
    related(STEP_F, cls=''),
])
STEP_FAQ = [
    ('How much will a ₹5,000 SIP with a 10% yearly step-up grow to in 20 years?',
     f'About {short(st[10][0])} on {short(st[10][1])} invested, at an assumed 12% a year. A flat ₹5,000 SIP would reach about {short(st[0][0])} on ₹12 lakh. '
     'Returns are assumed, not guaranteed.'),
    ('Does this calculator raise the SIP every month or every year?',
     'Every year. The amount stays the same for 12 instalments and then rises by your step-up percentage. Fund houses set their own top-up options, so check the frequencies yours allows.'),
    ('Is it better to start a bigger SIP or step up a smaller one?',
     f'Starting bigger grows more because the money is invested longer. At an assumed 12% over 20 years, ₹5,000 with a 10% yearly step-up ends at about the same value as a flat SIP of about '
     f'{inr(round(flat_match, -1))} a month. A step-up suits you if your income is lower today and expected to rise.'),
]
STEP_FIX = [
    ('<p>At 12% a year for 15 years, a flat ₹10,000 SIP grows to about',
     '<p>At an assumed 12% a year (not guaranteed) for 15 years, a flat ₹10,000 SIP grows to about'),
    ('<li>Use realistic returns: around 10–12% for diversified equity funds over long periods, 6–8%\n                            for debt funds. Returns are not guaranteed.</li>',
     '<li>Try more than one assumed return, such as 8%, 10% and 12%, and plan with the lower ones. Returns are assumed, not guaranteed.</li>'),
]
STEP_RE_FIX = [(r'[ \t]*<h2>Related calculators</h2>\n\s*<p><a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a> ·.*?</p>\n\n?', '')]

# ================================================================= Lumpsum
L_AMTS, L_RATES, L_YRS = (100000, 500000, 1000000), (10, 12), (5, 10, 20)
l_rows = [(f'{lakh(p)} at {r}%', *[short(lump(p, r, y)) for y in L_YRS]) for p in L_AMTS for r in L_RATES]
LUMP_A = legacy_section('a', 'lumpsum-table', card(
    'Lumpsum returns table: ₹1 lakh, ₹5 lakh and ₹10 lakh at an assumed 10% and 12%',
    f'<p class="lead fs-6">What a one-time investment would be worth after 5, 10 and 20 years. {ASSUMED}</p>\n'
    + table(['Invested', '5 years', '10 years', '20 years'], l_rows)
    + f'<p class="small text-muted">Same method as the calculator above: value = amount × (1 + return)<sup>years</sup>, compounded once a year. '
      f'Example: ₹5,00,000 at 12% for 10 years shows a matured amount of {inr(lump(500000, 12, 10))}.</p>')
    + card('How to read the lumpsum result', ul([
        '<b>Total Investment</b> is the amount you put in once.',
        '<b>Estimated returns</b> is the matured amount minus your investment. It depends entirely on the return you assume.',
        '<b>Matured Amount</b> is the value if the investment grew at exactly the assumed rate every year. Equity funds don\'t; some years are negative.',
        f'At an assumed 12% money roughly doubles in 6 years (₹1 lakh → {short(lump(100000, 12, 6))}); at 10%, in about 7 years ({short(lump(100000, 10, 7))}).',
        'A fixed deposit\'s rate is fixed when you open it; a mutual fund\'s is not. For a fixed-rate comparison use the <a href="/fixed-deposit-fd-calculator">FD calculator</a>.',
        'To find the yearly return your own investment actually earned, put its start and current value in the <a href="/cagr-calculator">CAGR calculator</a>.',
    ]) + f'<p class="lead fs-6 mb-0">{TAX}</p>')
    + card('Lumpsum vs SIP, and other calculators', sip_vs_lump()
           + '<p class="lead fs-6 mt-3 mb-2">More tools for planning:</p>\n' + related(LUMP_F)))
LUMP_FAQ = [
    ('How much will ₹1 lakh become in 10 years as a lumpsum?',
     f'About {short(lump(100000, 10, 10))} at an assumed 10% a year and about {short(lump(100000, 12, 10))} at an assumed 12%, compounded once a year as in this calculator. '
     'Returns are assumed, not guaranteed.'),
    ('Is lumpsum better than SIP?',
     f'Not always. If the market returns an assumed 12% from day one, ₹6 lakh invested at once grows to about {short(SVL_LUMP)} in 10 years against about {short(SVL_SIP)} '
     'from ₹5,000 a month, because all the money is invested longer. But a lumpsum is exposed to a fall soon after you invest; a SIP spreads that risk. Use the one that fits how your money arrives.'),
    ('How is lumpsum mutual fund profit taxed?',
     f'Only the gain is taxed, when you sell. {TAX_TEXT} Use the <a href="/capital-gain-tax-calculator">capital gains tax calculator</a> for your figure.'),
]
LUMP_FIX = [
    ('<label for="fd_toti" class="form-label">Interest Rate</label>', '<label for="emi-roi" class="form-label">Expected return (% a year)</label>'),
    ("<tr><td>Total Interest</td><td class='text-end'>", "<tr><td>Estimated returns</td><td class='text-end'>"),
    ('var xValues = ["Total Investment", "Total Interest"];', 'var xValues = ["Total Investment", "Estimated returns"];'),
]
LUMP_RE_FIX = [
    (r'<p class="lead fs-6">Yes, when used with accurate input data, online lumpsum calculators provide\s*highly accurate results\.</p>',
     '<p class="lead fs-6">The arithmetic is exact, but the result is only as good as the return you assume. Mutual funds do not earn a fixed rate, '
     'so treat the matured amount as an estimate, not a guaranteed figure.</p>'),
]

# ================================================================= SWP
C, SR = 2000000, 8
monthly_earn = C * swp_rate(SR)
sw_rows = []
for w in (10000, 15000, 20000, 25000):
    m, b240 = swp_run(C, SR, w)
    lasts = 'Does not run out' if m >= 1200 else f'About {yrs_mo(m)}'
    sw_rows.append((inr(w), inr(w * 12), lasts, short(b240) if b240 is not None else 'Ran out', short(w * min(m, 240))))
sw2_rows = [(f'{y} years', inr(swp_payout(C, SR, y)), short(swp_payout(C, SR, y) * y * 12)) for y in (10, 15, 20, 25)]
SWP_A = legacy_section('a', 'swp-table', card(
    f'SWP table: how long ₹20 lakh lasts at an assumed {SR}%',
    f'<p class="lead fs-6">₹20 lakh invested, a fixed amount taken out every month, the rest growing at an assumed {SR}% a year. {ASSUMED}</p>\n'
    + table(['Monthly withdrawal', 'Per year', 'Money lasts', 'Balance after 20 years', 'Withdrawn in 20 years'], sw_rows, hide=(1, 4))
    + f'<p class="small text-muted">Same method as the calculator above: {SR}% a year is turned into a monthly rate of (1.{SR:02d})<sup>1/12</sup> − 1 = {swp_rate(SR) * 100:.3f}%, '
      f'and each withdrawal is taken at the end of the month. At that rate ₹20 lakh earns about {inr(monthly_earn)} a month, so a smaller withdrawal never touches the capital.</p>\n'
    + f'<h3 class="h4 mt-4">How much can ₹20 lakh pay every month?</h3>\n'
    + f'<p class="lead fs-6">This is what the calculator above works out: the monthly withdrawal that uses up ₹20 lakh in exactly the period you choose, at an assumed {SR}%.</p>\n'
    + table(['Money to last', 'Monthly withdrawal', 'Total withdrawn'], sw2_rows)
    + f'<p class="small text-muted">Check a row: set ₹20,00,000, {SR}% and 20 years above and the calculator shows a monthly withdrawal of {inr(swp_payout(C, SR, 20))}.</p>')
    + card('How to read the SWP result', ul([
        '<b>Monthly Withdrawal</b> is the amount you can take every month so that the money runs out exactly at the end of the period, if the assumed return holds.',
        '<b>Total Withdrawal</b> is that amount × the number of months. It is more than you invested because the remaining money keeps earning.',
        'Withdraw less than the monthly figure and the money lasts longer; withdraw more and it runs out sooner (see the first table).',
        'Real returns vary. A fall in the early years hurts more, because you sell more units at low prices to pay the same amount. Many retirees keep 1–2 years of withdrawals in a safer fund for this reason.',
        'Only the gain inside each withdrawal is taxed, not the part that is your own money coming back.',
    ]) + f'<p class="lead fs-6 mb-0">{TAX}</p>')
    + card('Related calculators', '<p class="lead fs-6 mb-2">Build the corpus first with a SIP or a lumpsum, then plan withdrawals here:</p>\n'
           + related(SWP_F)
           + '<p class="lead fs-6 mt-3 mb-0">For a fixed, government-backed monthly income instead of a market-linked one, compare the '
             '<a href="/post-office-monthly-income-scheme-calculator">Post Office MIS calculator</a> and the <a href="/senior-citizens-savings-scheme-scss-calculator">SCSS calculator</a>.</p>'))
SWP_FAQ = [
    ('How long will ₹20 lakh last with a ₹20,000 monthly SWP?',
     f'About {yrs_mo(swp_run(C, SR, 20000)[0])} at an assumed {SR}% a year. At ₹15,000 a month it lasts about {yrs_mo(swp_run(C, SR, 15000)[0])}; at ₹10,000 it does not run out, '
     f'because ₹20 lakh earns about {inr(monthly_earn)} a month at that rate. Returns are assumed, not guaranteed.'),
    ('How much can I withdraw every month from ₹20 lakh for 20 years?',
     f'About {inr(swp_payout(C, SR, 20))} a month at an assumed {SR}% a year, which uses up the whole amount by the end of year 20. For 10 years it is about {inr(swp_payout(C, SR, 10))} a month.'),
    ('Is SWP income guaranteed?',
     'No. The fund units are sold at whatever the NAV is on the day, so the money can last longer or shorter than the calculator shows. If the fund falls, '
     'each withdrawal sells more units. For a fixed income, look at Post Office MIS, SCSS or a bank FD with monthly payout.'),
]
SWP_FIX = [
    ('<label for="fd_toti" class="form-label">Interest Rate</label>', '<label for="emi-roi" class="form-label">Expected return (% a year)</label>'),
    ('Monthly Withdrawl', 'Monthly Withdrawal'),
    ('Total Withdrawl', 'Total Withdrawal'),
    ('var xValues = ["Total Withdrawal", "Monthly Withdrawal"];', 'var xValues = ["Total Investment", "Monthly Withdrawal"];'),
    ('alt="Simple Interest Calculator in Rupees" title="Simple Interest Calculator in Rupees"', 'alt="SWP Calculator Online" title="SWP Calculator Online"'),
]
SWP_RE_FIX = [
    (r'decisions\. \*\*SWP\s+Calculator Online, SWP Calculator India: Making Informed\s+Financial Decisions\*\*', 'decisions. This article'),
    (r'\*\*SWP\s+Calculator Online, SWP Calculator India: Making Informed\s+Financial Decisions\*\*', 'this article'),
    (r'(id="totinv" onchange="dispInv\(\)">\s*<div class="row">\s*<span class="col">)0(</span>\s*<span class="text-end col">)1000000<',
     r'\g<1>100000\g<2>5000000<'),
    (r'<p class="lead fs-6">SWP calculators also factor in tax implications, ensuring investors are aware\s*of the potential tax liabilities.*?better financial planning\.</p>',
     '<p class="lead fs-6">This calculator does not deduct tax, so plan for it separately. Each withdrawal is partly your own money coming back '
     'and partly gain; only the gain is taxed, as a capital gain. See the tax note above.</p>'),
    (r'<p class="lead fs-6">SWP withdrawals may have tax implications\. Understanding the tax landscape in\s*India helps in effective tax planning alongside SWP strategies\.</p>',
     f'<p class="lead fs-6">Each SWP withdrawal sells fund units, so only the gain on the units sold is taxed, not the whole amount. {TAX_TEXT} '
     'Use the <a href="/capital-gain-tax-calculator">capital gains tax calculator</a> for your figure.</p>'),
]

# ================================================================= CAGR
c_cases = [(100000, 200000, 3), (100000, 200000, 5), (100000, 200000, 7), (100000, 200000, 10), (100000, 150000, 5), (100000, 300000, 10), (100000, 90000, 3)]
c_rows = [(lakh(a), lakh(b), f'{n}', pct(cagr(a, b, n)), pct(b / a - 1, 0)) for a, b, n in c_cases]
SIP12 = [(date(2025, m, 5), -10000) for m in range(1, 13)] + [(date(2026, 1, 5), 130000)]
X12 = xirr(SIP12)
LUMP5 = [(date(2021, 1, 1), -100000), (date(2026, 1, 1), 200000)]
X5 = xirr(LUMP5)


def measures(hc='h2', cls=''):
    rows = [
        ('Absolute return', '100%', pct(130000 / 120000 - 1)),
        ('CAGR', pct(cagr(1, 2, 5)), f'{pct(130000 / 120000 - 1)} (treats all ₹1.2 lakh as invested on day one — wrong for a SIP)'),
        ('XIRR', pct(X5), f'<b>{pct(X12)}</b>'),
    ]
    nl = '\n                    '
    return (f'<{hc}{cls}>Same money, three measures</{hc}>' + nl
            + f'<p>Two cases. A: ₹1 lakh invested on 1 Jan 2021, worth ₹2 lakh on 1 Jan 2026. B: a ₹10,000 SIP on the 5th of every month in 2025 (₹1.2 lakh in all), worth ₹1,30,000 on 5 Jan 2026.</p>' + nl
            + table(['Measure', 'A: one lumpsum', 'B: 12-month SIP'], rows, cls='table table-sm small align-middle mb-1 table-bordered') + nl
            + '<p class="small text-muted">For a single lumpsum, CAGR and XIRR agree (XIRR counts exact days, so it differs in the second decimal). For a SIP, CAGR understates '
              'the return because most instalments were invested for only a few months. Absolute return ignores time altogether. Example values are made up for illustration.</p>')


CAGR_A = gen_block('a', [
    '<h2>CAGR examples: how fast did the money grow?</h2>',
    '<p>Worked with the formula the calculator above uses. The amounts are examples, not returns of any real fund or index.</p>',
    table(['Start', 'End', 'Years', 'CAGR', 'Absolute return'], c_rows, hide=(4,)),
    f'<p class="small text-muted">Check a row: enter ₹1,00,000, ₹2,00,000 and 5 years above and the CAGR is {pct(cagr(1, 2, 5))}. Money doubles in 5 years at about 14.9% a year, in 10 years at about 7.2%.</p>',
    '<h2>How to read the CAGR result</h2>',
    ul([
        '<b>CAGR</b> is the steady yearly rate that turns your starting value into your final value over the period. The real path was almost certainly bumpier.',
        '<b>Absolute return</b> is the total gain as a percentage of what you started with, ignoring how long it took.',
        '<b>Total gain</b> is final value minus initial value, in rupees.',
        'The <b>doubling time</b> under the result tells you how long money takes to double at that CAGR.',
        'The <b>year table</b> shows the value each year if growth had been smooth — useful for comparing, not a record of what happened.',
        'CAGR fits one investment with one start and one end. If you added money or took some out along the way, use the <a href="/xirr-calculator">XIRR calculator</a>.',
    ], cls=''),
    measures(),
    '<h2>Related calculators</h2>',
    related(CAGR_F, cls='').replace('</ul>', '<li><a href="/compound-interest-calculator">Compound interest calculator</a></li>'
                                     '<li><a href="/inflation-calculator-india">Inflation calculator</a></li></ul>'),
])
CAGR_FAQ = [
    ('What CAGR doubles my money in 5 years?',
     f'About {pct(cagr(1, 2, 5))} a year. Doubling in 7 years needs about {pct(cagr(1, 2, 7))}, and in 10 years about {pct(cagr(1, 2, 10))}.'),
    ('Is CAGR the same as the average yearly return?',
     f'No. If an investment rises 50% one year and falls 50% the next, the simple average is 0%, but ₹1 lakh has become ₹75,000, a CAGR of {pct(cagr(1, 0.75, 2))}. CAGR reflects what actually happened to your money.'),
    ('Should I use CAGR for a holding of less than a year?',
     'Better not. The calculator accepts half years, but annualising a short period can make a small gain or loss look very large. For under a year, look at the absolute return.'),
]
CAGR_RE_FIX = [
    (r'[ \t]*<h2>Typical long-term CAGR in India \(for context\)</h2>.*?<p>Past returns do not guarantee future returns\.</p>\n\n?', ''),
    (r'[ \t]*<h2>Related calculators</h2>\n\s*<p><a href="lumpsum-calculator-online">Lumpsum calculator</a> ·.*?</p>\n\n?', ''),
    (r'<p>It depends on the asset\. Beating inflation \(about 4–6% in India\) is the minimum; 10–12% over the long term is considered good for equity investments\.</p>',
     '<p>It depends on the asset and the risk you took. At the least it should beat inflation over the same years (check with the <a href="/inflation-calculator-india">inflation calculator</a>), and you can compare it with what a fixed deposit would have paid over the same period. Past returns do not guarantee future returns.</p>'),
]

# ================================================================= XIRR
x_rows = [(f'{k + 1}', d.strftime('%-d %b %Y'), inr(a)) for k, (d, a) in enumerate(SIP12[:-1])] + \
         [('Value', SIP12[-1][0].strftime('%-d %b %Y'), '+' + inr(SIP12[-1][1]))]
XIRR_A = gen_block('a', [
    '<h2>Worked example: XIRR of a 12-month SIP</h2>',
    '<p>Suppose you ran a ₹10,000 SIP on the 5th of every month in 2025 and the units were worth ₹1,30,000 on 5 January 2026. The figures are made up for illustration.</p>',
    table(['#', 'Date', 'Amount (₹)'], x_rows),
    f'<p>You put in ₹1,20,000 and have ₹1,30,000: a gain of ₹10,000, or an absolute return of {pct(130000 / 120000 - 1)}. But the January instalment was invested for a year and the '
    f'December one for one month; on average the money was in for only about six and a half months. XIRR accounts for each date, giving <b>{pct(X12)} a year</b>.</p>',
    '<p class="small text-muted">Check it: click Clear above, enter the 12 dates as −10000 each and 5 Jan 2026 as 130000 (or use "Fill in a SIP automatically" and then change the last row\'s date to 2026-01-05).</p>',
    '<h2>Why XIRR and CAGR differ for a SIP</h2>',
    f'<p>CAGR needs one start date and one amount. Applied to this SIP it treats all ₹1.2 lakh as if it went in on 5 January 2025, so it reports {pct(130000 / 120000 - 1)} — the same as the '
    'absolute return, because the period is one year. That understates the real rate: most of the money earned the ₹10,000 gain in much less than a year. XIRR weights each instalment '
    'by how long it was invested, which is why fund statements report SIP returns as XIRR. For a single lumpsum with no top-ups, XIRR and the <a href="/cagr-calculator">CAGR</a> are practically the same.</p>',
    '<h2>How to read the XIRR result</h2>',
    ul([
        '<b>XIRR</b> is the yearly rate that makes all your dated investments and withdrawals balance out.',
        '<b>Total invested</b> adds up the negative amounts; <b>Total received / value</b> adds up the positive ones.',
        '<b>Absolute return</b> is the gain as a percentage of what you invested, ignoring time.',
        'Over periods shorter than a year XIRR annualises the result, so a small gain can show as a big yearly rate. Judge a SIP over several years.',
        '“Not found” usually means a sign is wrong: investments must be negative and the current value positive.',
    ], cls=''),
    measures(),
    '<h2>Related calculators</h2>',
    related(XIRR_F, cls=''),
])
XIRR_FAQ = [
    ('What is the XIRR of a ₹10,000 monthly SIP worth ₹1.3 lakh after a year?',
     f'If ₹10,000 went in on the 5th of every month in 2025 and the value was ₹1,30,000 on 5 January 2026, the XIRR is about {pct(X12)} a year, while the absolute return is only '
     f'{pct(130000 / 120000 - 1)}. XIRR is higher because most instalments were invested for only a few months.'),
    ('Can XIRR be negative?',
     'Yes. If the current value plus everything you withdrew is less than what you invested, XIRR is negative and shows the yearly rate of loss.'),
    ('What dates should I enter for XIRR?',
     'Use the date each instalment was actually invested (your fund statement lists them) and today\'s date for the current value. Leave out reinvested dividends, because that money never left the fund.'),
]
XIRR_FIX = [
    ('<p>Over 5 years or more, an XIRR of 10–14% is considered good for an equity fund in India. Over short periods XIRR swings a lot with the market, so judge it over the long term.</p>',
     '<p>There is no fixed number. Compare your XIRR with what the same money would have earned elsewhere over the same dates, such as a fixed deposit or the fund\'s benchmark index '
     'shown in its factsheet. Over short periods XIRR swings a lot with the market, so judge it over 5 years or more.</p>'),
]
XIRR_RE_FIX = [(r'[ \t]*<h2>Related calculators</h2>\n\s*<p><a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a> · <a href="step-up-sip-calculator">Step-up SIP</a> ·.*?</p>\n\n?', '')]

PAGES = {
    SIP_F: dict(a=SIP_A, faq=SIP_FAQ, fix=SIP_FIX, refix=SIP_RE_FIX, anchor='    <section class="my-5" id="intro">'),
    LUMP_F: dict(a=LUMP_A, faq=LUMP_FAQ, fix=LUMP_FIX, refix=LUMP_RE_FIX, anchor='    </header>\n', after=True),
    SWP_F: dict(a=SWP_A, faq=SWP_FAQ, fix=SWP_FIX, refix=SWP_RE_FIX, anchor='    </header>\n', after=True),
    STEP_F: dict(a=STEP_A, faq=STEP_FAQ, fix=STEP_FIX, refix=STEP_RE_FIX),
    CAGR_F: dict(a=CAGR_A, faq=CAGR_FAQ, fix=[], refix=CAGR_RE_FIX),
    XIRR_F: dict(a=XIRR_A, faq=XIRR_FAQ, fix=XIRR_FIX, refix=XIRR_RE_FIX),
}


# ---------------------------------------------------------------- page edits
def strip(s, tag):
    return re.sub(rf'<!-- inv-deep:{tag} -->.*?<!-- /inv-deep:{tag} -->\n', '', s, flags=re.S)


def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).replace(' ,', ',').replace(' .', '.').strip()


def legacy_faq(s, qa):
    s = strip(s, 'faq')
    i = s.index('id="faqs"')
    k = s.index('\n                </div>\n            </div>\n        </div>\n    </section>', i)
    if 'calculator that aligns with your financial goals and preferences.</p>' in s[i:k]:   # SWP: before the closing paragraph
        k = s.index('calculator that aligns with your financial goals and preferences.</p>', i) + len('calculator that aligns with your financial goals and preferences.</p>')
    body = ''.join(f'                    <p>{q}</p>\n                    <p class="lead fs-6">{a}</p>\n' for q, a in qa)
    return s[:k] + '\n<!-- inv-deep:faq -->\n' + body + '<!-- /inv-deep:faq -->' + s[k:]


def gen_faq(s, qa):
    s = strip(s, 'faq')
    i = s.index('<h2 id="faq">')
    k = s.index('                    <p class="small text-muted mt-5">Disclaimer', i)
    body = ''.join(f'                    <h3>{html.escape(q, quote=False)}</h3>\n                    <p>{a}</p>\n' for q, a in qa)
    s = s[:k] + '<!-- inv-deep:faq -->\n' + body + '<!-- /inv-deep:faq -->\n' + s[k:]
    # rebuild FAQPage JSON-LD from the visible FAQ
    seg = re.sub(r'<!--.*?-->', '', s[i:s.index('</section>', i)], flags=re.S)
    pairs = [(clean(q), clean(a)) for q, a in re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', seg, re.S)]
    m = next(m for m in re.finditer(r'(<script type="application/ld\+json">\n)(.*?)(\n    </script>)', s, re.S) if '"FAQPage"' in m.group(2))
    d = json.loads(m.group(2))
    d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]
    return s[:m.start(2)] + json.dumps(d, indent=2, ensure_ascii=False) + s[m.end(2):]


def check_dupes(f, s):
    i = s.find('id="faqs"') if f in LEGACY else s.find('<h2 id="faq">')
    seg = s[i:s.index('</section>', i)]
    qs = [clean(q).lower() for q in re.findall(r'<(?:p|h3)>(.*?\?)</(?:p|h3)>', seg, re.S)]
    qs = [re.sub(r'^q\d+[:.]\s*', '', q) for q in qs]
    d = {q for q in qs if qs.count(q) > 1}
    assert not d, (f, d)
    return len(qs)


def main():
    for f, c in PAGES.items():
        s = open(f, encoding='utf-8').read()
        for old, new in c['fix']:
            s = s.replace(old, new)
        for pat, rep in c['refix']:
            s = re.sub(pat, rep, s, flags=re.S)
        s = strip(s, 'a')
        if f in LEGACY:
            a = c['anchor']; assert a in s, (f, a)
            s = s.replace(a, a + c['a'] if c.get('after') else c['a'] + a, 1)
            s = legacy_faq(s, c['faq'])
            s = re.sub(r'<time pubdate="pubdate" datetime="[^"]*">Updated on : [^<]*</time>',
                       '<time pubdate="pubdate" datetime="2026-12-30">Updated on : Dec 30, 2026</time>', s, count=1)
        else:
            a = '                    <h2 id="faq">'; assert a in s, (f, a)
            s = s.replace(a, c['a'] + a, 1)
            s = gen_faq(s, c['faq'])
            s = re.sub(r'<time datetime="[\d-]+">Updated [^<]*</time>', '<time datetime="2026-12-30">Updated 30 December 2026</time>', s, count=1)
        s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{MODIFIED}"', s, count=1)
        n = check_dupes(f, s)
        open(f, 'w', encoding='utf-8').write(s)
        print(f, 'ok,', n, 'visible FAQs')
    subprocess.run([sys.executable, 'tools/sync-faq-schema.py', '--fix', *LEGACY], check=True)


if __name__ == '__main__':
    main()
