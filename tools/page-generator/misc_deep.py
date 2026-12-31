"""Deeper GST, DA, leave encashment, retirement and NPS vs PPF vs EPF pages (English), plus checks and small fixes on the
goal SIP and SGB redemption pages: worked tables, how-to-read notes, rules, cross-links, FAQs and fixes to stale text.

Every number is computed here with the same method as the page's own calculator script:
  GST         add: GST = amount x rate / 100;  remove: net = amount x 100 / (100 + rate)    (calc)
  DA          DA = basic x DA% ; rise = basic x (new - old)% ; arrears = rise x months    (calc)
  Leave       received = basic+DA / 30 x days; tax-free = lowest of received, Rs 25 lakh,
              10 x average basic+DA, average / 30 x min(days, 30 x years)                (calc)
  Retirement  corpus = sum of each retirement year's expense, rising with inflation and
              discounted at the post-retirement return; SIP paid at the start of each month,
              raised once a year                                                          (calc, sipFactor)
  NPS/PPF/EPF the page's own nps(), ppf() and epf() functions                             (calc)
Rates and defaults are read from each page's own inputs (DA rates, NPS/PPF/EPF/annuity rates, retirement assumptions),
so the tables move with the calculators. Returns are assumptions, not market facts, and every table says so.

All seven pages are built by generators (p_gst, p_batch7, p_retire, p_compare, p_goal, p_sgbred). p_batch7, p_compare and
p_sgbred are rebuilt by build_taxseason.sh, which runs this script after them; p_gst, p_retire and p_goal are not rebuilt
there (rebuilding them drops pipeline edits), so this script edits their built pages in place.

Idempotent: blocks sit between <!-- misc-deep:* --> markers and are replaced on every run; text fixes check before
replacing. Visible FAQs are <h3>/<p> pairs (not read by sync-faq-schema), so the FAQPage JSON-LD is rebuilt here from them.
"""
import html, json, os, re

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

MODIFIED = '2026-12-31T10:00:00+05:30'
GST_F = 'gst-calculator.html'
DA_F = 'da-calculator.html'
LE_F = 'leave-encashment-calculator.html'
RET_F = 'retirement-calculator.html'
CMP_F = 'nps-vs-ppf-vs-epf-calculator.html'
GOAL_F = 'goal-sip-calculator.html'
SGB_F = 'sgb-redemption-calculator.html'


# ---------------------------------------------------------------- helpers
def inr(n, dec=0):
    neg = n < 0
    n = abs(n)
    if dec:
        whole, frac = f'{n:.{dec}f}'.split('.')
    else:
        whole, frac = str(int(round(n))), ''
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        whole = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', head) + ',' + tail
    return ('−' if neg else '') + '₹' + whole + ('.' + frac if frac else '')


def short(v):
    if v >= 1e7:
        return f'₹{v / 1e7:.2f} crore'
    if v >= 1e5:
        return f'₹{v / 1e5:.1f}'.replace('.0', '') + ' lakh'
    return inr(v)


def pct(r):
    return f'{r:g}%'


def defaults(f):
    s = open(f, encoding='utf-8').read()
    out = {}
    for m in re.finditer(r'<input\b(.*?)>', s, re.S):
        a = m.group(1)
        if 'type="range"' in a:
            continue
        i, v = re.search(r'id="([^"]+)"', a), re.search(r'value="([^"]*)"', a)
        if i and v:
            out[i.group(1)] = float(v.group(1))
    return out


def table(head, rows, hide=(), cls='table table-sm small align-middle mb-1'):
    hc = lambda i: ' class="d-none d-sm-table-cell"' if i in hide else ''
    th = ''.join(f'<th scope="col"{hc(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td{hc(i)}>{c}</td>')
                                  for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="table-responsive"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def block(tag, parts):
    return f'<!-- misc-deep:{tag} -->\n' + ''.join(f'                    {p}\n' for p in parts) + f'<!-- /misc-deep:{tag} -->\n'


def strip(s, tag):
    return re.sub(rf'<!-- misc-deep:{tag} -->.*?<!-- /misc-deep:{tag} -->\n', '', s, flags=re.S)


def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).replace(' ,', ',').replace(' .', '.').strip()


def fix(s, old, new):
    """Replace old with new, allowing any whitespace (including line breaks) where old has a space."""
    pat = r'\s+'.join(re.escape(w) for w in old.split(' '))
    return re.sub(pat, lambda m: new, s)


ASSUMED = 'Returns here are assumptions you can change in the calculator, not forecasts or guarantees.'

# ---------------------------------------------------------------- GST
GST_AMT = 10000
GST_RATES = (5, 18, 40, 3)


def gst_add(a, r):
    return a, a * r / 100, a + a * r / 100


def gst_remove(a, r):
    net = a * 100 / (100 + r)
    return net, a - net, a


g_rows = []
for r in GST_RATES:
    _, ga, ta = gst_add(GST_AMT, r)
    nr, gr, _ = gst_remove(GST_AMT, r)
    g_rows.append((pct(r), inr(ga, 2), inr(ta, 2), inr(nr, 2), inr(gr, 2)))
split_rows = []
for r in (5, 18, 40):
    g = GST_AMT * r / 100
    split_rows.append((pct(r), f'{r / 2:g}% = {inr(g / 2, 2)}', f'{r / 2:g}% = {inr(g / 2, 2)}', f'{pct(r)} = {inr(g, 2)}'))
wrong = 1180 * 18 / 100
mrp5 = gst_remove(1000, 5)
g40 = gst_remove(GST_AMT, 40)

GST_A = block('a', [
    f'<h2>GST worked table: adding vs removing GST on {inr(GST_AMT)}</h2>',
    f'<p>The same {inr(GST_AMT)} at each GST 2.0 rate, worked both ways exactly as the calculator above does. '
    '<b>Add GST</b> when {0} is the price before tax (most business quotes). <b>Remove GST</b> when {0} already includes tax '
    '(an MRP or a shop bill).</p>'.format(inr(GST_AMT)),
    table(['GST rate', 'Add GST: GST', 'Add GST: bill total', 'Remove GST: net price', 'Remove GST: GST inside'], g_rows, hide=(1,)),
    f'<p class="small text-muted">Check a row: enter {inr(GST_AMT)}, “Before GST” and 18% above and the calculator shows GST {inr(1800, 2)} and a total of {inr(11800, 2)}. '
    'Switch to “Including GST” and it shows a net price of {0} and GST of {1}.</p>'.format(inr(gst_remove(GST_AMT, 18)[0], 2), inr(gst_remove(GST_AMT, 18)[1], 2)),
    f'<h2>CGST + SGST or IGST on {inr(GST_AMT)}</h2>',
    table(['GST rate', 'CGST (same state)', 'SGST / UTGST (same state)', 'IGST (another state)'], split_rows),
    '<p class="small text-muted">The buyer pays the same total either way. Within a state the tax is split half to the Centre (CGST) and half to the state (SGST, or UTGST in a Union Territory); '
    'between states the whole amount is IGST.</p>',
    '<h2>How to read the GST result</h2>',
    ul([
        '<b>Net amount (before GST)</b>: the price without tax. In “Including GST” mode this is the part of your amount that is not tax.',
        '<b>GST amount</b>: the tax on that net amount at the rate you picked.',
        '<b>Total amount (including GST)</b>: what the buyer pays: net amount + GST.',
        '<b>CGST / SGST or IGST rows</b>: how the GST amount is shown on the invoice, depending on the type of supply you picked.',
        '<b>The bar</b>: the share of the total that is price (blue) and tax (pink).',
    ]),
    '<h2>GST rules to keep in mind</h2>',
    ul([
        'The rate depends on the HSN code of the goods or the SAC code of the service. Check the CBIC rate notification for your item.',
        'Whether you charge CGST + SGST or IGST depends on whether the supply stays within one state or crosses a state border. Imports carry IGST.',
        'Prices printed for shoppers (MRP) already include GST. To find the tax inside, divide by (100 + rate) and multiply by 100 — never take the rate straight off the inclusive price.',
        'Exempt items (0%) carry no GST at all. Choose 0% in the calculator to see the price unchanged.',
        'GST replaced VAT and service tax from 1 July 2017. For old invoices see the <a href="vat-calculator">VAT calculator</a> and <a href="service-tax-calculator">service tax calculator</a>.',
    ]),
    '<h2>A common mistake</h2>',
    table(['₹1,180 including 18% GST', 'GST', 'Net price'], [
        ('Correct: 1,180 × 18 ÷ 118', inr(180, 2), inr(1000, 2)),
        ('Wrong: 18% of 1,180', inr(wrong, 2), inr(1180 - wrong, 2)),
    ]),
    f'<p class="small text-muted">Taking 18% of the inclusive price overstates the tax by {inr(wrong - 180, 2)}. Use “Including GST” in the calculator to get it right.</p>',
])
GST_FAQ = [
    ('How much GST is charged on ₹10,000 at 18%?',
     f'₹1,800, so the bill total is ₹11,800. Within a state that is CGST ₹900 + SGST ₹900; for another state it is IGST ₹1,800.'),
    ('How do I find the GST included in a ₹1,000 MRP at 5%?',
     f'Net price = 1,000 × 100 ÷ 105 = {inr(mrp5[0], 2)}, so the GST inside is {inr(mrp5[1], 2)}. Choose “Including GST” in the calculator to do this for any amount.'),
    ('How is GST at 40% calculated?',
     f'The same way as other rates. On ₹10,000 before tax, GST is ₹4,000 and the total ₹14,000. If ₹10,000 already includes 40% GST, the net price is {inr(g40[0], 2)} and the GST {inr(g40[1], 2)}.'),
    ('When is IGST charged instead of CGST and SGST?',
     'When the supply goes from one state to another, and on imports. Within the same state, CGST and SGST (or UTGST) are charged in equal halves.'),
]

# ---------------------------------------------------------------- DA
dd = defaults(DA_F)
DA_NOW, DA_PREV, ARM = dd['da'], dd['daOld'], int(dd['arm'])
B0 = dd['basic']
LEVELS = [(18000, 'Level 1'), (25500, 'Level 4'), (35400, 'Level 6'), (44900, 'Level 7'), (B0, 'Example'), (56100, 'Level 10'), (78800, 'Level 12')]


def da_calc(b, h=30):
    da = b * DA_NOW / 100
    inc = b * (DA_NOW - DA_PREV) / 100
    return da, inc, max(inc, 0) * ARM, b + da + b * h / 100


da_rows = []
for b, lv in LEVELS:
    da, inc, arr, g = da_calc(b)
    da_rows.append((f'{inr(b)} <span class="text-muted">({lv})</span>', inr(da), inr(inc), inr(arr), inr(g)))
d0 = da_calc(B0)
DA_A = block('a', [
    f'<h2>DA table at {pct(DA_NOW)}: pay matrix entry levels</h2>',
    f'<p>DA, the monthly rise from {pct(DA_PREV)} to {pct(DA_NOW)}, and {ARM} months of arrears for the entry basic pay of some 7th CPC pay matrix levels, '
    'worked exactly as the calculator above does. Your basic pay may be higher within your level; enter it above.</p>',
    table(['Basic pay', f'DA at {pct(DA_NOW)}', 'Rise a month', f'Arrears ({ARM} months)', 'Basic + DA + HRA (X city, 30%)'], da_rows, hide=(4,)),
    f'<p class="small text-muted">Check a row: the calculator opens at basic pay {inr(B0)}, DA {pct(DA_NOW)}, previous DA {pct(DA_PREV)}, {ARM} months and an X city, and shows DA {inr(d0[0])}, '
    f'a rise of {inr(d0[1])} a month, arrears of {inr(d0[2])} and basic + DA + HRA of {inr(d0[3])}.</p>',
    '<h2>How to read the DA result</h2>',
    ul([
        '<b>DA a month</b>: basic pay × the DA rate. DA is worked out on basic pay only, not on HRA or other allowances.',
        '<b>Rise a month</b>: what the latest hike adds, basic × (new rate − previous rate).',
        '<b>Arrears</b>: the rise × the months between the date the new rate applies from and the month it is first paid.',
        '<b>Basic + DA + HRA</b>: HRA is a share of basic pay that depends on your city class (30%, 20% or 10% in the calculator). Transport allowance and other allowances are not included.',
        '<b>8th Pay Commission table</b>: an estimate only. It multiplies basic by the fitment factor you choose and uses the lower HRA rates (24/16/8%) that apply when DA restarts at 0%.',
    ]),
    '<h2>Rules worth knowing</h2>',
    ul([
        'DA is revised twice a year, from 1 January and 1 July. The hike is usually announced a few months later and the months in between are paid as arrears.',
        'Pensioners get dearness relief (DR) on their basic pension at the same rate.',
        'DA is fully taxable as salary in both tax regimes. Use the <a href="income-tax-calculator">income tax calculator</a> on the higher salary, and the <a href="hra-calculator">HRA exemption calculator</a> if you pay rent.',
        'Where your service rules count DA as salary for retirement benefits, a DA hike also raises <a href="gratuity-calculator">gratuity</a> and <a href="leave-encashment-calculator">leave encashment</a>.',
    ]),
])
l1 = da_calc(18000)
l6 = da_calc(35400)
DA_FAQ = [
    (f'How much DA will I get on basic pay of ₹18,000?',
     f'At {pct(DA_NOW)}, {inr(l1[0])} a month. The hike from {pct(DA_PREV)} adds {inr(l1[1])} a month.'),
    (f'What is the DA arrear for {ARM} months on a basic pay of ₹35,400?',
     f'{inr(l6[1])} a month ({pct(DA_NOW - DA_PREV)} of ₹35,400) × {ARM} = {inr(l6[2])}.'),
    ('Is HRA calculated on basic pay plus DA?',
     'No. For central government employees HRA is a percentage of basic pay alone, set by city class. The calculator works it out that way.'),
    ('Do pensioners get the DA hike too?',
     'Yes. Dearness relief on pension moves with DA, so the same rate applies to your basic pension.'),
]

# ---------------------------------------------------------------- Leave encashment
LE_CAP = 2500000


def leave(s, d, y, a=None):
    a = a or s
    got = s / 30 * d
    lim = [got, LE_CAP, a * 10, a / 30 * min(d, 30 * int(y))]
    ex = min(lim)
    names = ['amount received', '₹25 lakh', '10 months’ salary', 'leave value']
    return got, ex, got - ex, ('none: all tax-free' if ex >= got else names[lim.index(ex)])


ld = defaults(LE_F)
LS, LD, LY = ld['sal'], int(ld['days']), int(ld['yrs'])
CASES = [(LS, 60, LY), (LS, 150, LY), (LS, 240, LY), (LS, 300, LY), (LS, LD, LY), (LS, 300, 8), (300000, 300, 25)]
le_rows = []
for s_, d_, y_ in CASES:
    got, ex, tx, why = leave(s_, d_, y_)
    le_rows.append((f'{inr(s_)}, {d_} days, {y_} yrs', inr(got), inr(ex), inr(tx), why))
l0 = leave(LS, LD, LY)
l300 = leave(LS, 300, LY)
l8 = leave(LS, 300, 8)
lhi = leave(300000, 300, 25)
d26 = LS / 26 * LD
LE_A = block('a', [
    '<h2>Leave encashment tax table (private sector, on leaving the job)</h2>',
    '<p>How much of the payout is tax-free for different leave balances and years of service, worked exactly as the calculator above does: '
    'pay at (basic + DA) ÷ 30 a day, and the tax-free part is the lowest of the four limits. The last month’s and the 10-month average basic + DA are taken as equal here.</p>',
    table(['Basic + DA, leave, service', 'You receive', 'Tax-free', 'Taxable', 'Limit that applies'], le_rows, hide=(4,)),
    f'<p class="small text-muted">Check a row: the calculator opens at {inr(LS)}, {LD} days and {LY} years and shows {inr(l0[0])} received, {inr(l0[1])} tax-free and {inr(l0[2])} taxable.</p>',
    '<h2>What the table shows</h2>',
    ul([
        f'<b>The 10-months limit</b> caps the tax-free part at {inr(LS * 10)} for anyone on {inr(LS)} a month, however much leave they have. Up to 300 days, nothing is taxable in the table; above that, the extra is taxed.',
        f'<b>Short service</b>: with 8 years of service, leave is valued at no more than 30 × 8 = 240 days, so 300 days leaves {inr(l8[2])} taxable.',
        f'<b>The ₹25 lakh limit</b> binds only at high salaries: on {inr(300000)} a month, 300 days pay {short(lhi[0])}, of which {inr(lhi[2])} is taxed.',
        'Government employees: the whole amount is tax-free at retirement, so the table does not apply.',
    ]),
    '<h2>How to read the result</h2>',
    ul([
        '<b>Leave encashment you receive</b>: (last basic + DA) ÷ 30 × leave days. If your employer divides by 26, '
        f'the payout is higher — {inr(d26)} instead of {inr(l0[0])} for {LD} days on {inr(LS)} — so check your leave policy.',
        '<b>Tax-free</b>: the lowest of the four limits shown in the calculator’s table.',
        '<b>Taxable</b>: added to your salary income for the year and taxed at your slab. Use the <a href="income-tax-calculator">income tax calculator</a> to see the tax.',
        'If you have already claimed some of the ₹25 lakh with an earlier employer, the limit left for you is lower; the calculator assumes none has been used.',
    ]),
    '<p>Leaving a job usually brings <a href="gratuity-calculator">gratuity</a> too, which has its own tax-free limit. For a government employee, '
    'see how a DA hike changes the payout with the <a href="da-calculator">DA calculator</a>, and plan the money with the <a href="retirement-calculator">retirement calculator</a>.</p>',
])
LE_FAQ = [
    (f'How much leave encashment is tax-free for 300 days on {inr(LS)} basic + DA?',
     f'With {LY} years of service, all {inr(l300[0])} is tax-free for a private-sector employee: it equals the 10-months limit and is below ₹25 lakh. With only 8 years of service, {inr(l8[1])} is tax-free and {inr(l8[2])} is taxable.'),
    ('Is leave encashment on resignation tax-free?',
     'Partly, for private-sector and PSU employees: the same lowest-of-four rule applies at resignation as at retirement. Leave encashed while you are still in the job is fully taxable.'),
    ('How is the leave value limit worked out?',
     'Leave is counted at no more than 30 days for each completed year of service, then valued at your average basic + DA ÷ 30 a day. With 8 years of service, at most 240 days count.'),
    ('Is leave encashed during service taxable?',
     'Yes. Encashing leave while you are still employed is taxed in full as salary in both regimes. The exemption applies only when you leave the job.'),
]

# ---------------------------------------------------------------- Retirement
rd = defaults(RET_F)


def sip_factor(i, months, step):
    v, s = 0, 1
    for m in range(1, months + 1):
        v = (v + s) * (1 + i)
        if m % 12 == 0:
            s *= 1 + step
    return v


def retire(age=rd['age'], ret=rd['ret'], life=rd['life'], exp=rd['exp'], inf=rd['inf'], pre=rd['pre'], post=rd['post'], sav=rd['sav'], step=rd['step']):
    inf, pre, post, step = inf / 100, pre / 100, post / 100, step / 100
    n, yrs = max(int(ret - age), 0), max(int(life - ret), 1)
    annual = exp * 12 * (1 + inf) ** n
    corpus = sum(annual * (1 + inf) ** k / (1 + post) ** k for k in range(yrs))
    fvs = sav * (1 + pre) ** n
    gap = max(0, corpus - fvs)
    sip = gap / sip_factor(pre / 12, n * 12, step) if n else 0
    flat = gap / sip_factor(pre / 12, n * 12, 0) if n else 0
    return dict(corpus=corpus, mon=annual / 12, fvs=fvs, gap=gap, sip=sip, flat=flat, annual=annual)


R0 = retire()
A, RA, LIFE, EXP, INF, PRE, POST, SAV, STEP = (int(rd['age']), int(rd['ret']), int(rd['life']), rd['exp'], rd['inf'], rd['pre'], rd['post'], rd['sav'], rd['step'])
ASSUME = (f'Assumptions: age {A}, retiring at {RA}, planning to {LIFE}, {inr(SAV)} already saved, {pct(PRE)} return before and {pct(POST)} after retirement, '
          f'SIP raised {pct(STEP)} a year')
exp_rows = []
for e in (30000, 50000, 75000, 100000):
    r = retire(exp=e)
    exp_rows.append((inr(e), inr(r['mon']), short(r['corpus']), inr(r['sip']), inr(r['flat'])))
inf_rows = []
for i_ in (5, 6, 7):
    r = retire(inf=i_)
    inf_rows.append((f'{pct(i_)}' + (' (calculator default)' if i_ == INF else ''), inr(r['mon']), short(r['corpus']), inr(r['sip']), inr(r['flat'])))
age_rows = []
for a_ in (25, 30, 35, 40, 45):
    r = retire(age=a_)
    age_rows.append((f'{a_}', short(r['corpus']), inr(r['sip']), inr(r['flat'])))
r40 = retire(age=40)
r5, r7 = retire(inf=5), retire(inf=7)
RET_A = block('a', [
    f'<h2>Retirement corpus table by monthly expenses ({pct(INF)} inflation)</h2>',
    f'<p>{ASSUME}, inflation {pct(INF)} a year. Every figure is worked exactly as the calculator above does. {ASSUMED}</p>',
    table(['Expenses today (a month)', f'Expenses at {RA} (a month)', 'Corpus needed', f'Monthly SIP rising {pct(STEP)} a year', 'Flat monthly SIP'], exp_rows, hide=(4,)),
    f'<p class="small text-muted">Check a row: the calculator opens at {inr(EXP)} a month and shows a corpus of {inr(R0["corpus"])}, expenses at retirement of {inr(R0["mon"])} a month and an SIP of {inr(R0["sip"])}.</p>',
    f'<h2>Same plan at 5%, 6% and 7% inflation</h2>',
    f'<p>{inr(EXP)} of monthly expenses today; other assumptions as above. Inflation is the assumption that moves the corpus most, because it compounds for {RA - A} years before retirement and every year after.</p>',
    table(['Inflation assumed', f'Expenses at {RA} (a month)', 'Corpus needed', f'Monthly SIP rising {pct(STEP)} a year', 'Flat monthly SIP'], inf_rows, hide=(4,)),
    '<h2>Starting later</h2>',
    f'<p>{inr(EXP)} of monthly expenses today, {pct(INF)} inflation, retiring at {RA}, {inr(SAV)} already saved; only the starting age changes.</p>',
    table(['Age today', 'Corpus needed', f'Monthly SIP rising {pct(STEP)} a year', 'Flat monthly SIP'], age_rows),
    '<p class="small text-muted">The corpus is smaller when you start later only because today’s expenses have fewer years to grow before you retire; the SIP still rises steeply because there is less time to invest.</p>',
    '<h2>How to read the result</h2>',
    ul([
        '<b>Corpus needed at retirement</b>: the lump sum that, earning the post-retirement return, pays your expenses every year until the plan-until age, with expenses rising by inflation each year.',
        '<b>Monthly expenses at retirement</b>: today’s expenses grown by inflation until you retire. This is what the same lifestyle will cost then.',
        '<b>Your savings by then</b>: what you have saved today, grown at the pre-retirement return. Enter EPF, PPF, NPS and fund balances you mean to use for retirement.',
        '<b>Gap to fill</b>: corpus needed minus your savings by then.',
        '<b>Monthly SIP needed</b>: the SIP, invested at the start of each month and raised by the step-up once a year, that fills the gap at the pre-retirement return. Set the step-up to 0% for a flat SIP.',
    ]),
    '<p>Plan the investing part with the <a href="step-up-sip-calculator">step-up SIP calculator</a>, compare safe options in the <a href="nps-vs-ppf-vs-epf-calculator">NPS vs PPF vs EPF calculator</a>, '
    'and see how the corpus could pay you a monthly income with the <a href="swp-calculator-online">SWP calculator</a>. The <a href="inflation-calculator-india">inflation calculator</a> shows what today’s expenses become.</p>',
])
RET_FAQ = [
    (f'How much SIP do I need to retire at {RA} with {inr(EXP)} monthly expenses?',
     f'Starting at {A}, about {inr(round(R0["sip"], -2))} a month if you raise it {pct(STEP)} every year, or about {inr(round(R0["flat"], -2))} a month kept flat. '
     f'That assumes {pct(INF)} inflation, {pct(PRE)} before and {pct(POST)} after retirement, {inr(SAV)} already saved and a plan to age {LIFE}.'),
    ('What if I start saving for retirement at 40 instead of 30?',
     f'With the same expenses and assumptions, the SIP rises from about {inr(round(R0["sip"], -2))} to about {inr(round(r40["sip"], -2))} a month (with a {pct(STEP)} yearly step-up). Ten fewer years of compounding has to be made up with your own money.'),
    ('How much does inflation change the retirement corpus?',
     f'A lot. For {inr(EXP)} a month today, the corpus needed is about {short(r5["corpus"])} at 5% inflation, {short(R0["corpus"])} at 6% and {short(r7["corpus"])} at 7%, with the other assumptions on this page.'),
    ('Should I count my EPF and PPF balance as savings?',
     'Yes, if you will use it for retirement. Enter it under savings you already have. The calculator grows it at your pre-retirement return; EPF and PPF earn their own declared rates, so check them with the EPF and PPF calculators.'),
]
RET_FIX = [
    ('For long-term planning, around 10–12% for an equity-heavy portfolio before retirement and 6–8% for a safer mix after retirement are common assumptions. Returns are not guaranteed.',
     f'There is no right number. The calculator opens at {pct(PRE)} before and {pct(POST)} after retirement as example assumptions, not forecasts. '
     'Try a lower return too: if the SIP is still affordable, your plan has room for weaker markets. Returns are not guaranteed.'),
]

# ---------------------------------------------------------------- NPS vs PPF vs EPF
cd = defaults(CMP_F)
CM, CY, RN, RP, RE, RAN = cd['amt'], int(cd['yrs']), cd['rN'], cd['rP'], cd['rE'], cd['rA']


def c_ppf(a, r, n):
    b = 0
    for _ in range(n):
        b = (b + a) * (1 + r)
    return b


def c_epf(m, r, n):
    b = 0
    for _ in range(n):
        i = 0
        for _ in range(12):
            b += m
            i += b * r / 12
        b += i
    return b


def c_nps(m, r, n):
    g, b = (1 + r) ** (1 / 12) - 1, 0
    for _ in range(n * 12):
        b = (b + m) * (1 + g)
    return b


def c_all(m, n, rn=RN):
    return c_nps(m, rn / 100, n), c_ppf(min(m, 12500) * 12, RP / 100, n), c_epf(m, RE / 100, n)


cmp_rows = []
for n in (10, 15, 20, CY, 30):
    if any(r[0] == f'{n} years' for r in cmp_rows):
        continue
    N_, P_, E_ = c_all(CM, n)
    cmp_rows.append((f'{n} years', short(N_), short(P_), short(E_), inr(CM * 12 * n)))
cmp_rows.sort(key=lambda r: int(r[0].split()[0]))
nps_rows = []
for rn in (8, 9, 10, 11):
    N_ = c_nps(CM, rn / 100, CY)
    nps_rows.append((f'{pct(rn)}' + (' (calculator default)' if rn == RN else ''), short(N_), short(N_ * 0.8 if N_ > 1200000 else N_), inr((N_ * 0.2 if N_ > 1200000 else 0) * RAN / 100 / 12)))
E25 = c_epf(CM, RE / 100, CY)
be = next(r / 10 for r in range(60, 140) if c_nps(CM, r / 1000, CY) >= E25)
P15 = c_ppf(min(CM, 12500) * 12, RP / 100, 15)
N8 = c_nps(CM, 0.08, CY)
CMP_A = block('a', [
    f'<h2>NPS vs PPF vs EPF table: {inr(CM)} a month</h2>',
    f'<p>What {inr(CM)} a month grows to in each, worked with the calculator’s own methods: PPF at {pct(RP)} (deposited yearly), EPF/VPF at {pct(RE)} (monthly, credited each March) '
    f'and NPS at an assumed {pct(RN)}. PPF and EPF rates change when the government revises them. {ASSUMED}</p>',
    table(['Years', f'NPS (assumed {pct(RN)})', f'PPF ({pct(RP)})', f'EPF / VPF ({pct(RE)})', 'You invest'], cmp_rows, hide=(4,)),
    f'<p class="small text-muted">Check a row: the calculator opens at {inr(CM)} a month for {CY} years and shows these {CY}-year figures. The NPS figure is the whole corpus; '
    'part of it must buy a pension (see the next table).</p>',
    f'<h2>What if NPS earns less or more?</h2>',
    f'<p>NPS has no fixed rate. Here is the {CY}-year NPS figure at four assumed returns, with the lump sum you could take and the pension from the rest at an assumed {pct(RAN)} annuity rate '
    '(private-sector rules from December 2025: up to 80% lump sum when the corpus is above ₹12 lakh).</p>',
    table(['NPS return assumed', 'NPS corpus', 'Lump sum (up to 80%)', 'Monthly pension'], nps_rows),
    f'<p class="small text-muted">At these assumptions NPS needs to earn about {be:g}% a year to match EPF/VPF at {pct(RE)} over {CY} years — and the EPF amount comes to you tax-free (see the table above), while the NPS pension is taxed as income.</p>',
    '<h2>How to read the result</h2>',
    ul([
        '<b>Corpus</b>: what each grows to. EPF and PPF figures depend on government rates staying the same; the NPS figure depends on your assumed return.',
        '<b>Lump sum you can take</b>: all of PPF and EPF; for NPS, the share the exit rules allow.',
        '<b>Tax-free part</b>: PPF and EPF maturity is tax-free in full; for NPS the Income-tax Act exempts 60% of the corpus.',
        '<b>Monthly pension</b>: only NPS has one, bought with the part you cannot take as cash, at the annuity rate you enter.',
        '<b>The PPF column</b> is capped at ₹12,500 a month, because PPF accepts at most ₹1.5 lakh a year.',
    ]),
    '<p>For one scheme in detail, use the <a href="ppf-calculator">PPF calculator</a>, <a href="epf-calculator">EPF calculator</a> or <a href="national-pension-system-nps-calculator">NPS calculator</a>. '
    'To see whether the total is enough, try the <a href="retirement-calculator">retirement calculator</a>.</p>',
])
CMP_FAQ = [
    (f'How much will {inr(CM)} a month in PPF grow to in 15 years?',
     f'About {short(P15)} at {pct(RP)}, on {inr(CM * 12 * 15)} deposited, if the rate stays the same. The calculator treats each year’s {inr(CM * 12)} as one deposit made before 5 April.'),
    ('What if NPS earns only 8% a year?',
     f'{inr(CM)} a month for {CY} years would grow to about {short(N8)}, less than EPF/VPF’s {short(E25)} at {pct(RE)}. On these figures NPS needs about {be:g}% a year to catch up.'),
    ('Why does the PPF column use ₹12,500 a month?',
     'PPF accepts at most ₹1.5 lakh a year, which is ₹12,500 a month. If you enter more, the PPF column stops at that limit.'),
    ('Is EPF and VPF interest taxable?',
     'Interest on the part of your own EPF and VPF contributions above ₹2.5 lakh a year is taxable at your slab. Interest on contributions up to that limit is not taxed.'),
]
CMP_FIX = [
    ('NPS has no fixed rate: long-term equity-heavy NPS funds have returned roughly 9–12% a year, but there is no guarantee.',
     f'NPS has no fixed rate: it depends on the markets and the funds you choose. The calculator’s {pct(RN)} is an assumption you can change, not a promise.'),
    ('NPS. It usually builds the biggest corpus, and in the old regime',
     'NPS. Because it invests in shares it can build a bigger corpus, but it is not guaranteed, and in the old regime'),
    ('NPS usually builds the largest corpus over 20+ years because it invests in shares, but returns are not guaranteed',
     'NPS can build a larger corpus over 20+ years because it invests in shares, but returns are not guaranteed'),
]

# ---------------------------------------------------------------- Goal SIP (check only: no invented return guide)
GOAL_FIX = [
    ('Up to 3 years away: around 7% (RD, FD or a short-term debt fund). Do not use equity for money you need soon.',
     'Up to 3 years away: use the rate your RD or FD actually offers. Do not use equity for money you need soon.'),
    ('3 to 7 years: around 9% (hybrid fund plus PPF or RD).',
     '3 to 7 years: a mix of deposits and funds; use a lower return than you would for a long goal.'),
    ('More than 7 years: 10–12% for a diversified equity or index fund. Returns are not guaranteed.',
     'More than 7 years: equity or index funds can suit, but their returns are not fixed. Try a couple of returns (say 10% and 12%) and plan with the higher SIP.'),
    ('Education costs in India have risen 8–10% a year; general prices about 5–6%.',
     'Pick a price rise that fits the goal: the education example on this page uses 8% and the retirement example 6%.'),
    ('About 7% for goals up to 3 years away, 9% for 3–7 years and 10–12% for longer goals invested in equity funds. Market returns are not guaranteed, so review the plan once a year.',
     'For goals a few years away, the rate your deposit actually pays. For long goals in equity funds there is no fixed return, so try more than one figure and plan with the higher SIP. Review the plan once a year.'),
]

# ---------------------------------------------------------------- SGB redemption (check only; bug fix)
# Bonds bought on the exchange and held 12 months or less: the page's own text says the gain is taxed at the slab rate,
# but the calculator charged 12.5% in every taxable case.
SGB_FIX = [
    ('var free = hold === 1 && exit === 1, gtax = free || gain <= 0 ? 0 : gain * 0.125 * 1.04,',
     'var free = hold === 1 && exit === 1, st = hold === 2 && y <= 1, gtax = free || gain <= 0 ? 0 : gain * (st ? slab : 0.125) * 1.04,'),
    ("NG.setText('rule', free ? T.free : T.tax);", "NG.setText('rule', free ? T.free : st ? T.st : T.tax);"),
    ('"tax": "From 1 April 2026 this gain is taxable: long-term capital gain at 12.5% plus 4% cess, with no indexation."}',
     '"tax": "From 1 April 2026 this gain is taxable: long-term capital gain at 12.5% plus 4% cess, with no indexation.", '
     '"st": "Bought on the stock exchange and held 12 months or less: the gain is short-term and taxed at your slab rate plus 4% cess."}'),
    ('Used for interest. At maturity for an original subscriber this is 8.',
     'Used for interest, and for the 12-month test if you bought on the exchange. At maturity for an original subscriber this is 8.'),
]


# ---------------------------------------------------------------- page edits
def gen_faq(s, qa):
    s = strip(s, 'faq')
    i = s.index('<h2 id="faq">')
    k = s.index('                    <p class="small text-muted mt-5">Disclaimer', i)
    body = ''.join(f'                    <h3>{html.escape(q, quote=False)}</h3>\n                    <p>{a}</p>\n' for q, a in qa)
    return s[:k] + '<!-- misc-deep:faq -->\n' + body + '<!-- /misc-deep:faq -->\n' + s[k:]


def faq_schema(s):
    i = s.index('<h2 id="faq">')
    seg = re.sub(r'<!--.*?-->', '', s[i:s.index('</section>', i)], flags=re.S)
    pairs = [(clean(q), clean(a)) for q, a in re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', seg, re.S)]
    m = next(m for m in re.finditer(r'(<script type="application/ld\+json">\n)(.*?)(\n    </script>)', s, re.S) if '"FAQPage"' in m.group(2))
    d = json.loads(m.group(2))
    d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]
    qs = [q.lower() for q, _ in pairs]
    assert len(qs) == len(set(qs)), 'duplicate FAQ'
    return s[:m.start(2)] + json.dumps(d, indent=2, ensure_ascii=False) + s[m.end(2):], len(pairs)


PAGES = {
    GST_F: dict(a=GST_A, faq=GST_FAQ, fix=[]),
    DA_F: dict(a=DA_A, faq=DA_FAQ, fix=[]),
    LE_F: dict(a=LE_A, faq=LE_FAQ, fix=[]),
    RET_F: dict(a=RET_A, faq=RET_FAQ, fix=RET_FIX),
    CMP_F: dict(a=CMP_A, faq=CMP_FAQ, fix=CMP_FIX),
    GOAL_F: dict(a=None, faq=None, fix=GOAL_FIX),
    SGB_F: dict(a=None, faq=None, fix=SGB_FIX, plain=True),
}


def main():
    for f, c in PAGES.items():
        s = open(f, encoding='utf-8').read()
        before = s
        for old, new in c['fix']:
            s = s.replace(old, new, 1) if c.get('plain') else fix(s, old, new)
        if c['a']:
            s = strip(s, 'a')
            anchor = '                    <h2>Related calculators</h2>'
            if anchor not in s:
                anchor = '                    <h2 id="faq">'
            assert anchor in s, (f, anchor)
            s = s.replace(anchor, c['a'] + anchor, 1)
        if c['faq']:
            s = gen_faq(s, c['faq'])
        s, n = faq_schema(s)
        if s != before:
            s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{MODIFIED}"', s, count=1)
            s = re.sub(r'<time datetime="[\d-]+">Updated [^<]*</time>', '<time datetime="2026-12-31">Updated 31 December 2026</time>', s, count=1)
        open(f, 'w', encoding='utf-8').write(s)
        print(f, 'ok,', n, 'visible FAQs')


if __name__ == '__main__':
    main()
