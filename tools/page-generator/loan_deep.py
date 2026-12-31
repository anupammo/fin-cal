"""Deeper loan EMI pages (English): home loan, car loan, personal loan and the general EMI calculator.

Adds worked tables computed here with the same method as each page's own calculator script:
  EMI      P x r x (1 + r)^n / ((1 + r)^n - 1), r = yearly rate / 12 / 100, n = months   (all four pages)
  Schedule month by month: interest = balance x r, principal = EMI - interest, summed per year
  Home     prepayment comes straight off the balance after that month's EMI; EMI stays the same (tenure shrinks)
  Car/PL   processing fee = loan x fee% x 1.18 (18% GST), added to the total cost
Rates used in the tables are examples, not any bank's rate, and every table says so.

Page types: home loan (p_homeloan.py), car loan and personal loan (p_batch7.py) are generated pages; the EMI
calculator (emi-calculator-online.html) is legacy static HTML whose filler article and broken calculator script
are replaced here. The loan hub (loan-emi-calculators.html) already has a "how to choose" guide and is left alone.
Re-run this script after rebuilding the generated pages (build_taxseason.sh does).

Idempotent: blocks sit between <!-- loan-deep:* --> markers and are replaced on every run.
"""
import html, json, math, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tax_rules import CURRENT as TAX

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

HOME_F = 'home-loan-emi-calculator.html'
CAR_F = 'car-loan-emi-calculator.html'
PL_F = 'personal-loan-emi-calculator.html'
EMI_F = 'emi-calculator-online.html'
MODIFIED = '2026-12-31T10:00:00+05:30'
LIM24 = TAX['limits']['home_loan']
LIM80C = TAX['limits']['c80']


# ---------------------------------------------------------------- formatting
def inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


def lakh(n, d=2):
    if n >= 1e7:
        return f'₹{n / 1e7:.{d}f} crore'
    return f'₹{n / 1e5:.{d}f} lakh'


def yrs_mo(m):
    y, r = divmod(int(m), 12)
    out = []
    if y:
        out.append(f'{y} year' + ('s' if y != 1 else ''))
    if r:
        out.append(f'{r} month' + ('s' if r != 1 else ''))
    return ' '.join(out) or '0 months'


# ---------------------------------------------------------------- loan maths (same as the pages' scripts)
def emi(p, rate, n):
    i = rate / 1200
    return p * i * (1 + i) ** n / ((1 + i) ** n - 1) if i else p / n


def schedule(p, rate, n, e=None, extra=0, lump=0, lump_at=0):
    """Year rows (year, principal, interest, prepaid, balance) and months taken, as the home-loan script does."""
    i = rate / 1200; e = e or emi(p, rate, n)
    b, m, rows, yp, yi, yx, tot = p, 0, [], 0, 0, 0, 0
    while b > 0.5 and m < 1200:
        m += 1
        it = b * i; pr = min(e - it, b)
        b -= pr; yp += pr; yi += it; tot += it
        x = min(extra, b); b -= x; yx += x
        if m == lump_at and lump > 0:
            x = min(lump, b); b -= x; yx += x
        if m % 12 == 0 or b <= 0.5:
            rows.append((math.ceil(m / 12), yp, yi, yx, max(b, 0)))
            yp = yi = yx = 0
        if n and m >= n and not extra and not lump:
            break
    return rows, m, tot


def balance_after(p, rate, n, months):
    i = rate / 1200; e = emi(p, rate, n); b = p
    for _ in range(months):
        b -= e - b * i
    return b


def months_to_repay(b, rate, e):
    i = rate / 1200
    return math.ceil(-math.log(1 - b * i / e) / math.log(1 + i))


def prepay_after(p, rate, n, months, amount):
    """Pay `amount` extra after `months` EMIs, keep the EMI: (months in total, interest saved)."""
    e = emi(p, rate, n); b = balance_after(p, rate, n, months)
    _, m_base, i_base = schedule(b, rate, 0, e=e)
    _, m_pre, i_pre = schedule(b - amount, rate, 0, e=e)
    return b, months + m_pre, i_base - i_pre


def loan_for_emi(e, rate, n):
    i = rate / 1200
    return e * (1 - (1 + i) ** -n) / i


def flat_to_reducing(flat, years):
    """Reducing-balance yearly rate that gives the same EMI as a flat rate."""
    target = (1 + flat / 100 * years) / (12 * years)          # EMI per rupee borrowed
    lo, hi = 0.0001, 60.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if emi(1, mid, years * 12) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def effective_rate(received, e, n):
    """Yearly rate (monthly rate x 12) at which `received` today equals n payments of e."""
    lo, hi = 0.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if loan_for_emi(e, mid, n) > received:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ---------------------------------------------------------------- html helpers
def table(head, rows, hide=(), cls='table table-sm small align-middle mb-1', bold=None):
    hc = lambda i: ' class="d-none d-sm-table-cell"' if i in hide else ''
    th = ''.join(f'<th scope="col"{hc(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join(('<tr class="fw-semibold">' if bold is not None and k == bold else '<tr>')
                 + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td{hc(i)}>{c}</td>') for i, c in enumerate(r)) + '</tr>'
                 for k, r in enumerate(rows))
    return f'<div class="table-responsive"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ul(items, cls=None):
    return (f'<ul class="{cls}">' if cls else '<ul>') + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def gen_block(tag, parts):
    return f'<!-- loan-deep:{tag} -->\n' + ''.join(f'                    {p}\n' for p in parts) + f'<!-- /loan-deep:{tag} -->\n'


def year_table(rows, pick=None):
    sel = [r for r in rows if pick is None or r[0] in pick]
    return table(['Year', 'Principal repaid', 'Interest paid', 'Balance at year end'],
                 [(r[0], inr(r[1]), inr(r[2]), inr(r[4])) for r in sel])


def income_rows(rate, n, incomes):
    return [(inr(t), inr(t * .4), lakh(loan_for_emi(t * .4, rate, n)), inr(t * .5)) for t in incomes]


INCOME_NOTE = ('<b>A guideline, not a rule.</b> Many lenders check that all your EMIs together (this loan plus any '
               'others) stay within roughly 40–50% of your monthly take-home pay; each lender sets its own limit and '
               'also looks at your credit score, job and age. Staying near 40% or below leaves room for savings, '
               'insurance and emergencies.')

FIXED_FLOAT = ul([
    '<b>Floating rate</b>: moves when the lender\'s benchmark moves. For bank loans this is usually an external '
    'benchmark such as the RBI repo rate, so falls and rises in the repo rate reach your loan, typically after a '
    'reset date. When the rate changes, lenders often change the remaining tenure first and keep the EMI the same — '
    'ask which they will do.',
    '<b>Fixed rate</b>: the rate stays the same for the period the agreement says (sometimes only the first few '
    'years, after which it turns floating). Your EMI is predictable, but the starting rate is usually higher and you '
    'don\'t gain when rates fall.',
])

CHARGES = ('<b>Charges to compare besides the rate</b>: a processing fee (a percentage of the loan or a flat amount, '
           'with 18% GST), documentation or legal and valuation fees on secured loans, late-payment charges, and '
           'part-prepayment or foreclosure charges. Ask for the full list in writing (the key fact statement) '
           'before you sign.')

# ================================================================ home loan
HP, HR, HY = 5000000, 8.5, 20
H_EMI = emi(HP, HR, HY * 12)
H_ROWS, _, H_INT = schedule(HP, HR, HY * 12)
H_Y1 = H_ROWS[0]
H_HALF = next(r[0] for r in H_ROWS if r[1] > r[2])          # first year principal > interest
H_TEN = [(y, emi(HP, HR, y * 12)) for y in (10, 15, 20, 25, 30)]
H_TEN_ROWS = [(f'{y} years', inr(e), lakh(e * y * 12 - HP), lakh(e * y * 12)) for y, e in H_TEN]
H_E30, H_E20, H_E15 = emi(HP, HR, 360), H_EMI, emi(HP, HR, 180)

# rate rise after 1 year: new EMI for the same end date, or same EMI and a longer tenure
H_B12 = balance_after(HP, HR, HY * 12, 12)


def rise(new):
    left = HY * 12 - 12
    e2 = emi(H_B12, new, left)
    _, m2, i2 = schedule(H_B12, new, 0, e=H_EMI)
    _, _, i_now = schedule(H_B12, HR, 0, e=H_EMI)
    return (f'{HR:g}% → {new:g}%', f'{inr(e2)} (+{inr(e2 - H_EMI)})', f'{yrs_mo(m2)} (+{yrs_mo(m2 - left)})',
            f'+{lakh(i2 - i_now)}', e2, m2)


H_RISE = [rise(HR + d) for d in (0.25, 0.5, 1.0)]

# prepayment examples (same as the calculator's prepayment boxes)
_, H_M5K, H_I5K = schedule(HP, HR, HY * 12, extra=5000)
_, H_ML, H_IL = schedule(HP, HR, HY * 12, lump=500000, lump_at=36)
_, H_ML10, H_IL10 = schedule(HP, HR, HY * 12, lump=500000, lump_at=120)
H_PRE_ROWS = [
    ('None', inr(H_EMI), lakh(H_INT), yrs_mo(240)),
    ('₹5,000 extra every month', inr(H_EMI), lakh(H_I5K), f'{yrs_mo(H_M5K)} (saves {lakh(H_INT - H_I5K)})'),
    ('₹5 lakh once, in year 3', inr(H_EMI), lakh(H_IL), f'{yrs_mo(H_ML)} (saves {lakh(H_INT - H_IL)})'),
    ('₹5 lakh once, in year 10', inr(H_EMI), lakh(H_IL10), f'{yrs_mo(H_ML10)} (saves {lakh(H_INT - H_IL10)})'),
]
H_INC = income_rows(HR, HY * 12, (50000, 75000, 100000, 150000, 200000))

HOME_A = gen_block('a', [
    f'<h2>Year-by-year schedule: ₹50 lakh at {HR:g}% for 20 years</h2>',
    f'<p>{HR:g}% is an <b>example rate</b>, not any bank\'s offer; put your own rate in the calculator. The EMI of '
    f'<b>{inr(H_EMI)}</b> stays the same, but what it pays for changes: in year 1, {inr(H_Y1[2])} of the '
    f'{inr(H_EMI * 12)} you pay goes to interest and only {inr(H_Y1[1])} to the loan. Principal overtakes interest '
    f'only in year {H_HALF}.</p>',
    year_table(H_ROWS, pick=(1, 2, 3, 5, 10, 15, 18, 20)),
    f'<p class="small text-muted">Check a row: the calculator\'s "Year-by-year repayment schedule" for ₹50 lakh, '
    f'{HR:g}% and 20 years shows the same figures. Total interest over 20 years: {inr(H_INT)}.</p>',
    '<h2>Effect of tenure: EMI vs total interest</h2>',
    f'<p>The same ₹50 lakh at the example rate of {HR:g}%. A longer tenure lowers the EMI a little but adds a lot '
    'of interest.</p>',
    table(['Tenure', 'EMI', 'Total interest', 'Total paid'], H_TEN_ROWS, hide=(3,), bold=2),
    f'<p class="small text-muted">Going from 20 to 30 years cuts the EMI by only {inr(H_E20 - H_E30)} a month '
    f'but adds {lakh(H_E30 * 360 - H_E20 * 240)} of interest. Going from 20 to 15 years costs {inr(H_E15 - H_E20)} '
    f'more a month and saves {lakh(H_E20 * 240 - H_E15 * 180)}. A common middle path: take the longer tenure for '
    'safety and prepay whenever you can.</p>',
    '<h2>What prepaying does on this loan</h2>',
    table(['Prepayment', 'EMI', 'Total interest', 'Loan closes in'], H_PRE_ROWS, hide=(1,)),
    '<p class="small text-muted">Same ₹50 lakh, example rate, EMI kept the same (the calculator\'s method). The '
    'same ₹5 lakh saves much more in year 3 than in year 10, because more of the loan is still outstanding.</p>',
    '<h2>Can you afford the EMI? A take-home pay check</h2>',
    f'<p>{INCOME_NOTE}</p>',
    table(['Take-home pay a month', 'EMI at 40%', f'Loan it supports ({HR:g}%, 20 years)', 'EMI at 50%'],
          H_INC, hide=(3,)),
    f'<p class="small text-muted">"Loan it supports" uses the example rate and assumes no other EMIs; subtract '
    f'existing EMIs first. For the ₹50 lakh example ({inr(H_EMI)} a month), 40% means a take-home pay of about '
    f'{inr(H_EMI / .4)}. Work out your take-home pay with the <a href="/salary-calculator">in-hand salary '
    'calculator</a>.</p>',
    '<h2>Fixed or floating rate?</h2>',
    FIXED_FLOAT,
    f'<p>What a rate rise does to the ₹50 lakh example if it comes after the first year (balance then: '
    f'{inr(H_B12)}, 19 years left):</p>',
    table(['Rate change', 'New EMI, same end date', 'Or: same EMI, tenure becomes', 'Extra interest (longer tenure)'],
          [r[:4] for r in H_RISE], hide=(3,)),
    '<p class="small text-muted">Example rates only. Keeping the EMI and stretching the tenure costs more interest '
    'than paying the higher EMI; if you can afford it, ask your lender to raise the EMI instead.</p>',
    '<h2>Home loan tax benefit: a worked example (old regime)</h2>',
    ul([f'In year 1 of the example you pay about {inr(H_Y1[2])} of interest, but Section 24(b) allows at most '
        f'<b>{inr(LIM24)}</b> a year for a self-occupied house.',
        f'The {inr(H_Y1[1])} of principal counts towards Section 80C, but the <b>{inr(LIM80C)}</b> 80C limit is '
        'shared with EPF, PPF, ELSS, life insurance and the rest — see how much room is left with the '
        '<a href="/80c-tax-saving-calculator">80C planner</a>.',
        'If you own the house jointly and both of you are borrowers paying the EMI, each of you can claim your own '
        'share within your own limits.',
        'The new tax regime gives neither deduction for a self-occupied house. Check which regime is better for you '
        'with the <a href="/old-vs-new-tax-regime-calculator">old vs new regime calculator</a>.']),
    f'<p class="small">{CHARGES}</p>',
    '<p>All loan calculators: <a href="/loan-emi-calculators">loan and EMI calculators</a>.</p>',
])

HOME_FAQ = [
    (f'How much interest will I pay in the first year of a ₹50 lakh home loan?',
     f'At an example rate of {HR:g}% for 20 years, about {inr(H_Y1[2])} of the {inr(H_EMI * 12)} you pay in year 1 is '
     f'interest; only {inr(H_Y1[1])} reduces the loan. The share of principal grows every year.'),
    ('How much home loan can I get on a ₹1 lakh take-home salary?',
     f'If you keep the EMI at 40% of take-home pay (₹40,000) and have no other EMIs, that supports about '
     f'{lakh(loan_for_emi(40000, HR, 240))} over 20 years at an example rate of {HR:g}%. Lenders set their own limits '
     'and also look at your credit score, age and other loans.'),
    ('Is a 30-year home loan better than a 20-year one?',
     f'The EMI is lower, but not by much: on ₹50 lakh at an example {HR:g}%, {inr(H_E30)} against {inr(H_E20)}. Total '
     f'interest rises from {lakh(H_E20 * 240 - HP)} to {lakh(H_E30 * 360 - HP)}. A longer tenure with regular '
     'prepayments keeps the EMI safe and the interest down.'),
    ('What happens to my EMI when the repo rate goes up?',
     'If your loan is floating and linked to the repo rate, the rate rises at the next reset. Lenders often keep the '
     f'EMI and extend the tenure: on the ₹50 lakh example, a 0.5% rise after year 1 stretches the loan to '
     f'{yrs_mo(H_RISE[1][5])}, or raises the EMI to {inr(H_RISE[1][4])} if you keep the end date.'),
]

# ================================================================ car loan
CP, CD, CR, CY, CF = 1000000, 200000, 9, 5, 0.5
CL = CP - CD
C_EMI = emi(CL, CR, CY * 12)
C_ROWS, _, C_INT = schedule(CL, CR, CY * 12)
C_FEE = CL * CF / 100 * 1.18
C_TEN = [(y, emi(CL, CR, y * 12)) for y in (3, 4, 5, 6, 7)]
C_TEN_ROWS = [(f'{y} years', inr(e), inr(e * y * 12 - CL), (lambda x: '—' if x < 1 else '+' + inr(x))(e * y * 12 - C_TEN[0][1] * 36))
              for y, e in C_TEN]
C_DOWN = [(f'{int(d * 100)}% ({inr(CP * d)})', inr(CP * (1 - d)), inr(emi(CP * (1 - d), CR, 60)),
           inr(emi(CP * (1 - d), CR, 60) * 60 - CP * (1 - d))) for d in (.1, .2, .3, .4)]
C_FLAT = [(f'{f:g}% flat', inr((CL + CL * f / 100 * CY) / (CY * 12)), inr(CL * f / 100 * CY),
           f'about {flat_to_reducing(f, CY):.1f}%') for f in (4, 5, 6)]
C_B24, C_PRE_M, C_PRE_SAVE = prepay_after(CL, CR, 60, 24, 100000)
C_INC = [(inr(t), inr(t * .1), inr(t * .4), inr(t * .5)) for t in (40000, 60000, 80000, 100000, 150000)]

CAR_A = gen_block('a', [
    f'<h2>Year-by-year schedule: ₹8 lakh at {CR:g}% for 5 years</h2>',
    f'<p>The calculator\'s default: a ₹10 lakh car with ₹2 lakh down. {CR:g}% is an <b>example rate</b>, not any '
    f'lender\'s offer. EMI <b>{inr(C_EMI)}</b>; total interest {inr(C_INT)}; processing fee at an example '
    f'{CF:g}% plus GST {inr(C_FEE)}.</p>',
    year_table(C_ROWS),
    '<p class="small text-muted">Check a row: open "Year-by-year schedule" under the calculator with its default '
    'inputs and the figures match.</p>',
    '<h2>Effect of tenure: EMI vs total interest</h2>',
    table(['Tenure', 'EMI', 'Total interest', 'Extra interest vs 3 years'], C_TEN_ROWS, hide=(3,), bold=2),
    f'<p class="small text-muted">₹8 lakh at the example rate of {CR:g}%. A car loses value every year; with a '
    '6–7 year loan you can owe more than the car is worth for a long time, which hurts if you want to sell it or it '
    'is written off.</p>',
    '<h2>Effect of the down payment</h2>',
    table(['Down payment on ₹10 lakh', 'Loan', 'EMI (5 years)', 'Total interest'], C_DOWN, hide=(3,), bold=1),
    '<h2>Flat rate vs reducing rate</h2>',
    f'<p>Some dealers and lenders quote a <b>flat rate</b>: interest is charged on the full loan for the whole '
    f'tenure, even as you repay it. The same EMI expressed as a normal reducing-balance rate (what this calculator '
    f'and banks\' EMI formula use) is almost double. On ₹8 lakh for 5 years:</p>',
    table(['Quoted flat rate', 'EMI', 'Total interest', 'Same as a reducing rate of'], C_FLAT, hide=(2,)),
    '<p class="small text-muted">Always compare loans on the reducing-balance rate (or the APR in the key fact '
    'statement), never a flat rate against a reducing one.</p>',
    '<h2>Prepaying a car loan</h2>',
    f'<p>Paying ₹1 lakh extra after 2 years of the ₹8 lakh example (balance then {inr(C_B24)}) and keeping the EMI '
    f'closes the loan in {yrs_mo(C_PRE_M)} instead of 5 years and saves about {inr(C_PRE_SAVE)} of interest. '
    'Many car loans are fixed-rate and charge a part-prepayment or foreclosure fee, often a few per cent of the '
    'amount; subtract it from the saving before you decide.</p>',
    '<h2>Can you afford it? A take-home pay check</h2>',
    f'<p>The 20/4/10 rule above keeps all car costs (EMI, fuel, insurance) under 10% of income. Lenders look at a '
    f'wider limit for all your EMIs together. {INCOME_NOTE}</p>',
    table(['Take-home pay a month', 'Car costs at 10%', 'All EMIs at 40%', 'All EMIs at 50%'], C_INC, hide=(3,)),
    f'<p class="small">{CHARGES}</p>',
    '<p>All loan calculators: <a href="/loan-emi-calculators">loan and EMI calculators</a>.</p>',
])

CAR_FAQ = [
    ('What is the EMI on a ₹5 lakh car loan for 5 years?',
     f'At an example rate of {CR:g}%, about {inr(emi(500000, CR, 60))} a month, with total interest of about '
     f'{inr(emi(500000, CR, 60) * 60 - 500000)}. Over 3 years the EMI is about {inr(emi(500000, CR, 36))}.'),
    ('What does a flat interest rate on a car loan mean?',
     f'Interest is charged on the full loan for the whole tenure, not on the falling balance. A 5% flat rate for 5 '
     f'years costs about the same as a {flat_to_reducing(5, 5):.1f}% reducing-balance rate, so compare loans on the '
     'reducing rate.'),
    ('Does a bigger down payment reduce the EMI?',
     f'Yes. On a ₹10 lakh car at an example {CR:g}% for 5 years, 20% down gives an EMI of about '
     f'{inr(emi(800000, CR, 60))}; 30% down brings it to about {inr(emi(700000, CR, 60))} and cuts total interest too.'),
]

# ================================================================ personal loan
PP, PR, PY, PF = 500000, 12, 3, 2
P_EMI = emi(PP, PR, PY * 12)
P_ROWS, _, P_INT = schedule(PP, PR, PY * 12)
P_TEN = [(y, emi(PP, PR, y * 12)) for y in (1, 2, 3, 4, 5)]
P_TEN_ROWS = [(f'{y} year' + ('s' if y > 1 else ''), inr(e), inr(e * y * 12 - PP), inr(e * y * 12 + PP * PF / 100 * 1.18))
              for y, e in P_TEN]


def fee_row(f):
    fee = PP * f / 100 * 1.18
    return (f'{f:g}%', inr(fee), inr(PP - fee), f'about {effective_rate(PP - fee, P_EMI, PY * 12):.1f}%')


P_FEE = [fee_row(f) for f in (0, 1, 2, 3)]
P_B12, P_PRE_M, P_PRE_SAVE = prepay_after(PP, PR, 36, 12, 100000)
P_INC = income_rows(PR, 36, (30000, 50000, 75000, 100000))

PL_A = gen_block('a', [
    f'<h2>Year-by-year schedule: ₹5 lakh at {PR:g}% for 3 years</h2>',
    f'<p>The calculator\'s default. {PR:g}% is an <b>example rate</b>, not any lender\'s offer; your rate depends on '
    f'your credit score, income, employer and other loans. EMI <b>{inr(P_EMI)}</b>, total interest {inr(P_INT)}.</p>',
    year_table(P_ROWS),
    '<p class="small text-muted">Check a row: open "Year-by-year schedule" under the calculator with its default '
    'inputs and the figures match.</p>',
    '<h2>Effect of tenure: EMI vs total cost</h2>',
    table(['Tenure', 'EMI', 'Total interest', f'Total cost with {PF:g}% fee + GST'], P_TEN_ROWS, hide=(3,), bold=2),
    f'<p class="small text-muted">₹5 lakh at the example rate of {PR:g}%. Pick the shortest tenure whose EMI you can '
    'pay comfortably every month.</p>',
    '<h2>The real cost: how the processing fee raises your rate</h2>',
    f'<p>The fee is cut from the money you receive, but you repay EMIs on the full ₹5 lakh. Measured on the money in '
    f'your hand, the loan costs more than the quoted {PR:g}% (₹5 lakh, 3 years, EMI {inr(P_EMI)}):</p>',
    table(['Processing fee', 'Fee with 18% GST', 'You receive', 'Effective yearly rate'], P_FEE, hide=(1,)),
    '<p class="small text-muted">Effective rate = the monthly rate at which the amount you receive equals the 36 EMIs, '
    '× 12. Lenders show a similar figure as the APR in the key fact statement; compare that across lenders.</p>',
    '<h2>Can you afford the EMI? A take-home pay check</h2>',
    f'<p>{INCOME_NOTE}</p>',
    table(['Take-home pay a month', 'EMI at 40%', f'Loan it supports ({PR:g}%, 3 years)', 'EMI at 50%'], P_INC, hide=(3,)),
    '<p class="small text-muted">Assumes no other EMIs or credit card dues; subtract them first.</p>',
    '<h2>Prepaying or closing early</h2>',
    f'<p>Paying ₹1 lakh extra after the first year of the ₹5 lakh example (balance then {inr(P_B12)}) and keeping the '
    f'EMI closes the loan in {yrs_mo(P_PRE_M)} instead of 3 years and saves about {inr(P_PRE_SAVE)} of interest. '
    'Most personal loans are fixed-rate, and many lenders allow part-prepayment or foreclosure only after a set '
    'number of EMIs, with a charge; subtract it from the saving. Ask for a foreclosure letter and a no-dues '
    'certificate when you close the loan.</p>',
    f'<p class="small">{CHARGES} Some lenders and apps quote a flat or monthly rate, which looks lower than it is — '
    'see <a href="/car-loan-emi-calculator">flat vs reducing rate</a>.</p>',
    '<p>All loan calculators: <a href="/loan-emi-calculators">loan and EMI calculators</a>.</p>',
])

PL_FAQ = [
    ('What is the EMI on a ₹10 lakh personal loan for 5 years?',
     f'At an example rate of {PR:g}%, about {inr(emi(1000000, PR, 60))} a month, with total interest of about '
     f'{inr(emi(1000000, PR, 60) * 60 - 1000000)}. Over 3 years the EMI is about {inr(emi(1000000, PR, 36))}.'),
    ('How much personal loan can I get on a ₹50,000 salary?',
     f'If all your EMIs stay within 40% of a ₹50,000 take-home pay (₹20,000) and you have no other loans, that EMI '
     f'repays about {lakh(loan_for_emi(20000, PR, 36))} over 3 years at an example {PR:g}%. Lenders set their own '
     'limits.'),
    ('What is the APR of a personal loan?',
     'The yearly cost including fees, not just the interest rate. A 2% fee (plus GST) on a 3-year loan at 12% '
     f'makes the effective rate about {effective_rate(PP - PP * .02 * 1.18, P_EMI, 36):.1f}%, because you receive '
     'less but repay the full amount.'),
]

# ================================================================ general EMI calculator (legacy page)
EP, ER, EY = 1000000, 10, 5
E_EMI = emi(EP, ER, EY * 12)
E_ROWS, _, E_INT = schedule(EP, ER, EY * 12)
E_TEN_ROWS = [(f'{y} years', inr(emi(EP, ER, y * 12)), inr(emi(EP, ER, y * 12) * y * 12 - EP),
               inr(emi(EP, ER, y * 12) * y * 12)) for y in (3, 5, 7, 10)]
E_RATE_ROWS = [(f'{r:g}%', inr(emi(EP, r, 60)), inr(emi(EP, r, 60) * 60 - EP), inr(emi(EP, r, 60) * 60))
               for r in (8, 9, 10, 11, 12, 14)]
E_FLAT = flat_to_reducing(5, 5)
E_B24, E_PRE_M, E_PRE_SAVE = prepay_after(EP, ER, 60, 24, 100000)
E_STEP = [emi(EP, r + 1, 60) - emi(EP, r, 60) for r in (8, 9, 10, 11, 12)]


def lcard(h, body):
    return ('                    <div class="card shadow border-0 my-4"><div class="card-body px-3 px-md-5">\n'
            f'                        <h2 class="h4 my-3">{h}</h2>\n                        {body}\n'
            '                    </div></div>\n')


EMI_FAQ = [
    ('How is EMI calculated?',
     'EMI = P × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1), where P is the loan, r the yearly rate ÷ 12 ÷ 100 '
     f'and n the number of months. ₹10 lakh at an example {ER:g}% for 5 years gives {inr(E_EMI)}.'),
    ('How does the loan tenure affect the EMI amount?',
     'A longer tenure lowers the EMI but raises the total interest; a shorter one does the opposite. On ₹10 lakh at '
     f'an example {ER:g}%, 5 years means {inr(E_EMI)} a month and {inr(E_INT)} of interest; 10 years means '
     f'{inr(emi(EP, ER, 120))} a month but {inr(emi(EP, ER, 120) * 120 - EP)} of interest.'),
    ('Is the EMI the same every month?',
     'Yes, for a fixed rate. Each month the interest part falls and the principal part rises. On a floating-rate loan '
     'the EMI or the tenure changes when the rate is reset.'),
    ('Does the EMI include the processing fee or insurance?',
     'No. The processing fee (with 18% GST) is usually taken from the loan when it is paid out, and insurance is a '
     'separate cost. Add them to compare the full cost of two loans.'),
    ('Can I prepay a loan to reduce the total interest?',
     f'Yes. Paying ₹1 lakh extra after 2 years of the ₹10 lakh example and keeping the EMI saves about '
     f'{inr(E_PRE_SAVE)} of interest. Floating-rate loans to individuals cannot carry a foreclosure charge under RBI '
     'rules; fixed-rate loans may, so check your agreement.'),
    ('What is the difference between a flat rate and a reducing rate?',
     'A flat rate charges interest on the full loan for the whole tenure; a reducing rate charges it on the balance '
     f'still owed, which is how this calculator works. A 5% flat rate over 5 years equals about {E_FLAT:.1f}% reducing.'),
    ('How much of my salary can go to EMIs?',
     'A common guideline is to keep all EMIs together within about 40–50% of take-home pay, and nearer 40% to leave '
     'room for savings. Lenders set their own limits; it is a guideline, not a rule.'),
]


def emi_article():
    rows_y = year_table(E_ROWS)
    body = (
        lcard('What is an EMI?',
              '<p class="lead fs-6">An EMI (equated monthly instalment) is the fixed amount you pay every month to repay '
              'a loan with interest. It works the same way for a home, car, bike, personal, education or consumer '
              'loan: banks and NBFCs charge interest each month on the balance still owed (the reducing-balance '
              'method), so early EMIs are mostly interest and later ones mostly principal.</p>'
              '<p class="ng-formula lead fs-6">EMI = P × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1)<br>'
              'P = loan amount, r = yearly rate ÷ 12 ÷ 100, n = number of months</p>'
              f'<p class="lead fs-6 mb-0"><b>Example:</b> ₹10 lakh at {ER:g}% (an example rate, not a quote) for 5 years: '
              f'EMI <b>{inr(E_EMI)}</b>, total interest {inr(E_INT)}, total paid {inr(E_EMI * 60)}. These are the '
              'calculator\'s default inputs.</p>')
        + lcard('Year-by-year schedule for the example', rows_y
                + '<p class="small text-muted mb-0">Open "Year-by-year schedule" under the calculator: the rows match.</p>')
        + lcard('Effect of tenure and rate',
                '<p class="lead fs-6">₹10 lakh at the example rate of 10%:</p>'
                + table(['Tenure', 'EMI', 'Total interest', 'Total paid'], E_TEN_ROWS, hide=(3,), bold=1)
                + '<p class="lead fs-6 mt-3">₹10 lakh for 5 years at different example rates:</p>'
                + table(['Rate', 'EMI', 'Total interest', 'Total paid'], E_RATE_ROWS, hide=(3,), bold=2)
                + f'<p class="small text-muted mb-0">Each 1% of rate adds {inr(min(E_STEP))}–{inr(max(E_STEP))} a month here. A longer '
                  'tenure lowers the EMI but costs more interest in total.</p>')
        + lcard('Before you borrow',
                ul([f'<b>EMI and take-home pay.</b> {INCOME_NOTE.replace("<b>A guideline, not a rule.</b>", "A guideline, not a rule:")}',
                    '<b>Fixed or floating.</b> A floating rate moves with the lender\'s benchmark (for bank loans, '
                    'usually an external benchmark such as the RBI repo rate); a fixed rate stays put for the period in '
                    'the agreement. Bank home loans are usually floating; car, bike and personal loans are often fixed.',
                    f'<b>Flat vs reducing rate.</b> A quoted "flat" rate charges interest on the full loan all through; '
                    f'5% flat over 5 years is about {E_FLAT:.1f}% on the reducing balance. Compare loans on the '
                    'reducing rate or the APR.',
                    f'<b>Prepayment.</b> Extra payments go straight to principal. ₹1 lakh paid after 2 years of the '
                    f'₹10 lakh example, EMI unchanged, closes the loan in {yrs_mo(E_PRE_M)} and saves about '
                    f'{inr(E_PRE_SAVE)} of interest. Floating-rate loans to individuals cannot carry a foreclosure '
                    'charge under RBI rules; fixed-rate loans may.',
                    '<b>' + CHARGES.split('</b>')[0].replace('<b>', '') + '</b>' + CHARGES.split('</b>', 1)[1],
                    '<b>Pay on time.</b> A missed EMI brings a late fee and is reported to credit bureaus, which can '
                    'raise the rate on your next loan.'], cls='lead fs-6 mb-0'))
        + lcard('Calculators for each kind of loan',
                ul(['<a href="/home-loan-emi-calculator">Home loan EMI calculator</a> — with monthly and one-time '
                    'prepayment',
                    '<a href="/car-loan-emi-calculator">Car loan EMI calculator</a> — with down payment and processing fee '
                    '(use it for a bike loan too)',
                    '<a href="/personal-loan-emi-calculator">Personal loan EMI calculator</a> — with processing fee and '
                    'GST',
                    '<a href="/simple-interest-calculator">Simple interest</a> and '
                    '<a href="/compound-interest-calculator">compound interest</a> calculators',
                    '<a href="/loan-emi-calculators">All loan and EMI calculators</a>'], cls='lead fs-6 mb-0'))
    )
    faq = ''.join(f'                    <p>{q}</p>\n                    <p class="lead fs-6">{a}</p>\n' for q, a in EMI_FAQ)
    return ('<!-- loan-deep:article -->\n    <section class="my-5" id="emi-guide">\n        <div class="container">\n'
            '            <div class="row">\n                <div class="col-12">\n' + body
            + '                </div>\n            </div>\n        </div>\n    </section>\n'
            '    <section class="my-5" id="faqs">\n        <div class="container">\n            <div class="row">\n'
            '                <div class="col-12">\n                    <h2 class="h4 my-4">Frequently asked questions</h2>\n'
            + faq + '                </div>\n            </div>\n        </div>\n    </section>\n<!-- /loan-deep:article -->\n')


EMI_SCHED = '''<!-- loan-deep:sched -->
                                    <details class="mt-3"><summary class="fw-semibold lead fs-6">Year-by-year schedule</summary>
                                        <div class="table-responsive mt-2"><table class="table table-sm small align-middle mb-0">
                                            <thead><tr><th scope="col">Year</th><th scope="col" class="text-end">Principal</th><th scope="col" class="text-end">Interest</th><th scope="col" class="text-end">Balance</th></tr></thead>
                                            <tbody id="emiYears"></tbody></table></div>
                                    </details>
<!-- /loan-deep:sched -->
'''

EMI_JS = r'''<!-- loan-deep:js -->
    <script>
        (function () {
            var $ = function (id) { return document.getElementById(id); }, chart;
            function f(x) { return '₹' + Math.round(x).toLocaleString('en-IN'); }
            function show() {
                $('inv-disp').textContent = (+$('totinv').value).toLocaleString('en-IN');
                $('roi-disp').textContent = $('emi-roi').value;
                $('dur-disp').textContent = $('dage').value;
            }
            window.dispInv = window.dispROI = window.dispTime = show;
            function resultEMI() {
                show();
                var p = +$('totinv').value, i = $('emi-roi').value / 1200, n = Math.round($('dage').value * 12);
                if (!p || !n) { $('myTbl').innerHTML = ''; $('emiYears').innerHTML = ''; return; }
                var emi = i ? p * i * Math.pow(1 + i, n) / (Math.pow(1 + i, n) - 1) : p / n, total = emi * n, interest = total - p;
                $('myTbl').innerHTML = '<tbody><tr><td>Monthly EMI</td><td class="text-end"><span class="fs-5">' + f(emi) + '</span></td></tr>' +
                    '<tr><td>Total interest</td><td class="text-end"><span class="fs-5">' + f(interest) + '</span></td></tr>' +
                    '<tr><td>Total payment (principal + interest)</td><td class="text-end"><span class="fs-5">' + f(total) + '</span></td></tr></tbody>';
                var rows = '', b = p;
                for (var y = 1; y <= Math.ceil(n / 12); y++) {
                    var yp = 0, yi = 0;
                    for (var m = 0; m < 12 && b > 0.5; m++) { var it = b * i, pr = Math.min(emi - it, b); b -= pr; yp += pr; yi += it; }
                    rows += '<tr><td>' + y + '</td><td class="text-end">' + f(yp) + '</td><td class="text-end">' + f(yi) + '</td><td class="text-end">' + f(Math.max(b, 0)) + '</td></tr>';
                }
                $('emiYears').innerHTML = rows;
                if (window.Chart) {
                    if (chart) chart.destroy();
                    chart = new Chart('myChart', { type: 'pie', data: { labels: ['Principal', 'Total interest'],
                        datasets: [{ backgroundColor: ['#03a9f4', '#f50057'], data: [Math.round(p), Math.round(interest)] }] },
                        options: { legend: { display: true } } });
                }
            }
            window.resultEMI = resultEMI;
            ['totinv', 'emi-roi', 'dage'].forEach(function (id) { $(id).addEventListener('input', resultEMI); });
            resultEMI();
        })();
    </script>
<!-- /loan-deep:js -->
'''

EMI_DESC = ('EMI calculator for any loan: home, car, bike, personal or education. See your monthly EMI, total '
            'interest and a year-by-year schedule, and how tenure and rate change them.')


def strip(s, tag):
    return re.sub(rf'<!-- loan-deep:{tag} -->.*?<!-- /loan-deep:{tag} -->\n', '', s, flags=re.S)


def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).replace(' ,', ',').replace(' .', '.').strip()


def gen_faq(s, qa):
    s = strip(s, 'faq')
    i = s.index('<h2 id="faq">')
    k = s.index('                    <p class="small text-muted mt-5">Disclaimer', i)
    body = ''.join(f'                    <h3>{html.escape(q, quote=False)}</h3>\n                    <p>{a}</p>\n' for q, a in qa)
    s = s[:k] + '<!-- loan-deep:faq -->\n' + body + '<!-- /loan-deep:faq -->\n' + s[k:]
    seg = re.sub(r'<!--.*?-->', '', s[i:s.index('</section>', i)], flags=re.S)
    pairs = [(clean(q), clean(a)) for q, a in re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', seg, re.S)]
    m = next(m for m in re.finditer(r'(<script type="application/ld\+json">\n)(.*?)(\n    </script>)', s, re.S) if '"FAQPage"' in m.group(2))
    d = json.loads(m.group(2))
    d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]
    qs = [q.lower() for q, _ in pairs]
    assert len(qs) == len(set(qs)), qs
    return s[:m.start(2)] + json.dumps(d, indent=2, ensure_ascii=False) + s[m.end(2):], len(pairs)


def do_generated(f, block, faq, fix=()):
    s = open(f, encoding='utf-8').read()
    for old, new in fix:
        s = s.replace(old, new)
    s = strip(s, 'a')
    a = '                    <h2>Related calculators</h2>'
    assert a in s, (f, a)
    s = s.replace(a, block + a, 1)
    s, n = gen_faq(s, faq)
    s = re.sub(r'<time datetime="[\d-]+">Updated [^<]*</time>', '<time datetime="2026-12-31">Updated 31 December 2026</time>', s, count=1)
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{MODIFIED}"', s, count=1)
    open(f, 'w', encoding='utf-8').write(s)
    print(f, 'ok,', n, 'FAQs')


def do_emi():
    f = EMI_F
    s = open(f, encoding='utf-8').read()
    # article: replace the old filler (first run) or the previous block
    if '<!-- loan-deep:article -->' in s:
        s = re.sub(r'<!-- loan-deep:article -->.*?<!-- /loan-deep:article -->\n', lambda m: emi_article(), s, flags=re.S)
    else:
        m = re.search(r'    <section>\n        <div class="container">\n            <div class="row">\n                <div class="col-12">\n'
                      r'                    <h2 class="h4 my-5">Introduction : EMI Calculator</h2>.*?(?=    <section class="internal-links)', s, re.S)
        assert m, 'emi filler'
        s = s[:m.start()] + emi_article() + s[m.end():]
    # calculator script
    if '<!-- loan-deep:js -->' in s:
        s = re.sub(r'<!-- loan-deep:js -->.*?<!-- /loan-deep:js -->\n', lambda m: EMI_JS, s, flags=re.S)
    else:
        m = re.search(r'    <script>\n        function dispInv\(\).*?</script>\n', s, re.S)
        assert m, 'emi js'
        s = s[:m.start()] + EMI_JS + s[m.end():]
    # schedule under the result
    s = strip(s, 'sched')
    a = '                                    </div> <canvas id="myChart"></canvas>\n'
    assert a in s, 'canvas'
    s = s.replace(a, a + EMI_SCHED, 1)
    # inputs: sensible ranges, live display, label fix
    for old, new in [
        ('<input type="range" class="form-range" min="0" max="5000000" step="100000"\n                                            value="1000000" id="totinv" onchange="dispInv()">',
         '<input type="range" class="form-range" min="10000" max="5000000" step="10000"\n                                            value="1000000" id="totinv" onchange="dispInv()">'),
        ('<span class="col">0</span>\n                                            <span class="text-end col">5000000</span>',
         '<span class="col">₹10,000</span>\n                                            <span class="text-end col">₹50 lakh</span>'),
        ('<span class="fs-4" id="inv-disp">1000000</span>', '<span class="fs-4" id="inv-disp">10,00,000</span>'),
        ('<label class="form-label">Principal Amount </label>', '<label for="totinv" class="form-label">Loan amount</label>'),
        ('<label for="fd_toti" class="form-label">Interest Rate</label>', '<label for="emi-roi" class="form-label">Interest rate (yearly)</label>'),
        ('<label class="form-label">EMI Duration</label>', '<label for="dage" class="form-label">Loan tenure</label>'),
        ('<input type="range" class="form-range" min="5" max="15" step=".1" value="10"', '<input type="range" class="form-range" min="5" max="24" step=".1" value="10"'),
        ('<span class="col">5</span>\n                                            <span class="text-end col">15</span>',
         '<span class="col">5%</span>\n                                            <span class="text-end col">24%</span>'),
        ('<input type="range" class="form-range" min="1" max="20" step="1" value="5"', '<input type="range" class="form-range" min="1" max="30" step="1" value="5"'),
        ('<span class="col">1</span>\n                                            <span class="text-end col">20</span>',
         '<span class="col">1 yr</span>\n                                            <span class="text-end col">30 yr</span>'),
        ('<h1 class="lead fs-3 mb-5 px-5">Bike Loan EMI Calculator Online : Making Informed\n                                    Decisions</h1>',
         '<h1 class="lead fs-3 mb-5 px-5">EMI Calculator: monthly instalment, interest and schedule for any loan</h1>'),
    ]:
        s = s.replace(old, new)
    s = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)"\n\s+content=")[^"]*(">)',
               lambda m: m.group(1) + EMI_DESC + m.group(2), s)
    s = s.replace('                "https://nivesguru.in/bike-loan-emi-calculator.svg",\n', '')
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{MODIFIED}"', s, count=1)
    s = re.sub(r'<time pubdate="pubdate" datetime="[^"]*">Updated on : [^<]*</time>',
               '<time pubdate="pubdate" datetime="2026-12-31">Updated on : Dec 31, 2026</time>', s, count=1)
    open(f, 'w', encoding='utf-8').write(s)
    print(f, 'ok,', len(EMI_FAQ), 'FAQs')
    subprocess.run([sys.executable, 'tools/sync-faq-schema.py', '--fix', f], check=True, stdout=subprocess.DEVNULL)


def main():
    do_generated(HOME_F, HOME_A, HOME_FAQ)
    do_generated(CAR_F, CAR_A, CAR_FAQ)
    do_generated(PL_F, PL_A, PL_FAQ)
    do_emi()


if __name__ == '__main__':
    main()
