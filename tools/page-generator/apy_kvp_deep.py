"""Deeper English APY and KVP pages (apy-calculator.html, kvp-calculator.html). Both are legacy static HTML.

APY: a contribution table by joining age, read programmatically from the page's own calculator script (the PFRDA chart
coded in npsCalc()) and cross-checked against the page's full chart table; the rules; FAQs. Also adds the missing
age-40 row to the full chart and corrects a few wrong statements (co-contribution, retirement age, eligibility).

KVP: rate and doubling period read from the page's rate-check line; a maturity table; KVP vs NSC vs Post Office TD
(5 years) vs bank FD, with NSC and TD rates read from their own pages' rate-check lines; the rules; FAQs. Also fixes
the calculator's stale tenure (it compounded 10.25 years, so ₹10,000 showed ~₹20,990 instead of ₹20,000) and text
that wrongly claimed 80C / "no minimum".

Idempotent: blocks sit between <!-- apykvp-deep:* --> markers and are replaced on re-run; text fixes check first.
Run, then:  python3 tools/sync-faq-schema.py --fix apy-calculator.html kvp-calculator.html
"""
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DATE = '2026-12-27T10:00:00+05:30'
for f in ('national-savings-certificate-nsc-calculator.html', 'post-office-time-deposit-td-calculator.html', 'bank-fd-calculator.html',
          'fixed-deposit-fd-calculator.html', 'national-pension-system-nps-calculator.html', 'ppf-calculator.html',
          '80c-tax-saving-calculator.html', 'income-tax-calculator.html', 'kvp-calculator.html', 'apy-calculator.html'):
    assert os.path.exists(f), f


def inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


def lakh(n):
    return f'₹{n / 100000:g} lakh'


def put(s, tag, block, anchor):
    s = re.sub(rf'<!-- apykvp-deep:{tag} -->.*?<!-- /apykvp-deep:{tag} -->\n', '', s, flags=re.S)
    assert anchor in s, anchor
    return s.replace(anchor, block + anchor, 1)


def put_faq(s, qa):
    s = re.sub(r'<!-- apykvp-deep:faq -->.*?<!-- /apykvp-deep:faq -->\n', '', s, flags=re.S)
    i = s.index('id="faqs"')
    k = s.index('                </div>\n            </div>\n            <div class="row">\n                <div class="col-12">\n                    <hr>', i)
    html = ''.join(f'                    <p>{q}</p>\n                    <p class="lead fs-6">{a}</p>\n' for q, a in qa)
    return s[:k] + '<!-- apykvp-deep:faq -->\n' + html + '<!-- /apykvp-deep:faq -->\n' + s[k:]


def fix(s, pairs):
    for old, new in pairs:
        if old in s:
            s = s.replace(old, new, 1)
        else:
            assert new in s, ('missing', old[:70])
    return s


def finish(s):
    s = re.sub(r'"dateModified": "[^"]+"', f'"dateModified": "{DATE}"', s, count=1)
    s = re.sub(r'<time pubdate="pubdate" datetime="[\d-]+">Modified : [^<]+</time>',
               '<time pubdate="pubdate" datetime="2026-12-27">Modified : Dec 27, 2026</time>', s, count=1)
    return s


def rules_card(h, items, note=''):
    li = ''.join(f'<li>{i}</li>' for i in items)
    return (f'<div class="card shadow border-0 my-4"><div class="card-body px-3 px-md-5"><h2 class="h3 my-3">{h}</h2>'
            f'<ul class="lead fs-6 mb-2">{li}</ul>{note}</div></div>')


# =====================================================================================  APY
F = 'apy-calculator.html'
s = open(F, encoding='utf-8').read()
js = s[s.index('function npsCalc()'):]
js = js[:js.index('document.getElementById("pminv")')]
PENS = (1000, 2000, 3000, 4000, 5000)
assert [int(x) for x in re.findall(r'invdisp == (\d+)', js)] == list(PENS[:4]), 'pension branches changed'
pairs = [(int(a), int(v)) for a, v in re.findall(r'age == (\d+)\) \{\s*invpm = (\d+);', js)]
assert len(pairs) == 23 * 5, len(pairs)
CHART = {}
for k, p in enumerate(PENS):
    grp = pairs[k * 23:(k + 1) * 23]
    assert [a for a, _ in grp] == list(range(18, 41)), p
    for a, v in grp:
        CHART[(a, p)] = v
# cross-check with the page's own full chart table (ages 18-39)
AGE_TH = '<td>Starting Age</td>' if '<td>Starting Age</td>' in s else '<td>Satrting Age</td>'
tbl = s[s.index(AGE_TH):]
tbl = tbl[:tbl.index('</tbody>')]
for row in re.findall(r'<tr>(.*?)</tr>', tbl, re.S)[1:]:
    c = [int(x.replace(',', '')) for x in re.findall(r'<td>([\d,]+)</td>', row)]
    if c:
        assert c[1] == 60 - c[0] and c[2:] == [CHART[(c[0], p)] for p in PENS], ('chart mismatch', c)
CORPUS = {1000: '₹1.7 lakh', 2000: '₹3.4 lakh', 3000: '₹5.1 lakh', 4000: '₹6.8 lakh', 5000: '₹8.5 lakh'}  # from the chart's own header
assert '<strong>₹8.50</strong> lakh of Corpus return' in s and '<strong>₹1.70</strong> lakh of Corpus return' in s

AGES = (18, 20, 25, 30, 35, 40)
HIDE = {2000, 4000}
hc = lambda p: ' class="d-none d-sm-table-cell"' if p in HIDE else ''
th = ''.join(f'<th scope="col"{hc(p)}>{inr(p)}</th>' for p in PENS)
rows = ''.join(f'<tr><th scope="row" class="text-nowrap">{a} <span class="small text-muted">({60 - a} yrs)</span></th>'
               + ''.join(f'<td{hc(p)}>{inr(CHART[(a, p)])}</td>' for p in PENS) + '</tr>' for a in AGES)
paid = lambda a, p: CHART[(a, p)] * 12 * (60 - a)
APY_A = f'''<!-- apykvp-deep:apy -->
    <section class="my-5" id="apy-chart-quick">
        <div class="container">
            <div class="row">
                <div class="col-lg-7 col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-3 px-md-5">
                            <h2 class="h3 my-3">APY monthly contribution by joining age</h2>
                            <p class="lead fs-6">What you pay every month until 60 for each pension. Column headings are the monthly pension you get from 60.</p>
                            <div class="table-responsive">
                                <table class="table table-sm lead fs-6 align-middle">
                                    <thead><tr><th scope="col">Join at</th>{th}</tr></thead>
                                    <tbody>{rows}</tbody>
                                </table>
                            </div>
                            <p class="small text-muted mb-0">From the Government's fixed APY contribution chart (monthly contributions). On a phone, the ₹2,000 and ₹4,000 columns are in the <a href="#formula">full chart for every age</a> below. Quarterly and half-yearly contributions are higher in the same proportion. Corpus returned to the nominee after both you and your spouse: {CORPUS[1000]} for a ₹1,000 pension up to {CORPUS[5000]} for ₹5,000.</p>
                        </div>
                    </div>
                </div>
                <div class="col-lg-5 col-12">
                    {rules_card('Atal Pension Yojana rules at a glance', [
                        '<b>Who can join:</b> Indian citizens aged 18 to 40 with a savings account at a bank or post office.',
                        '<b>Income-tax payers cannot join</b> from 1 October 2022. If a taxpayer joined after that date, the account is closed and the contributions are returned.',
                        '<b>Pay until 60:</b> contributions run until you turn 60, and the pension starts from 60.',
                        '<b>Auto-debit:</b> the amount is debited from your savings account monthly, quarterly or half-yearly; keep enough balance on the due date.',
                        '<b>Late payment:</b> a small penalty is charged for each month of delay.',
                        '<b>After you:</b> on your death the same pension goes to your spouse for life; after both of you, the corpus goes to your nominee.',
                        '<b>Tax:</b> contributions qualify for deduction under Section 80CCD(1) in the old tax regime (relevant to people who joined before October 2022). The pension is taxable.',
                    ], f'<p class="small text-muted mb-0">Example: joining at 18 for a ₹5,000 pension means paying {inr(CHART[(18, 5000)])} a month, about {inr(paid(18, 5000))} in 42 years. Joining at 40 costs {inr(CHART[(40, 5000)])} a month, about {inr(paid(40, 5000))} in 20 years. Compare with the <a href="/national-pension-system-nps-calculator">NPS calculator</a> if you want a larger, market-linked pension.</p>')}
                </div>
            </div>
        </div>
    </section>
<!-- /apykvp-deep:apy -->
'''
APY_FAQ = [
    ('How much should I contribute at 25 for a ₹5,000 pension in APY?',
     f'{inr(CHART[(25, 5000)])} a month for 35 years, until you turn 60. At 25, a ₹1,000 pension costs {inr(CHART[(25, 1000)])} a month and ₹3,000 costs {inr(CHART[(25, 3000)])}.'),
    ('What is the APY contribution at age 40 for ₹5,000 pension?',
     f'{inr(CHART[(40, 5000)])} a month for 20 years. 40 is the last age at which you can join; at 30 the same pension costs {inr(CHART[(30, 5000)])} a month.'),
    ('Is APY contribution eligible for tax deduction?',
     'Yes, under Section 80CCD(1) in the old tax regime, within the overall ₹1.5 lakh limit shared with 80C. Since income-tax payers cannot join from 1 October 2022, this matters mainly to people who joined before that date and later started paying tax. The pension you receive is taxable.'),
]
FIX_APY = [
    ('''<p class="lead fs-6">In the case of death, accumulated amount of pension wealth will be paid to
                        spouse, who is the default nominee or the nominee prescribed by the subscriber for the APY
                        account.</p>''',
     '''<p class="lead fs-6">After 60: the same pension is paid to your spouse for life, and after both of you
                        the corpus goes to your nominee. Before 60: your spouse can continue the account in your name
                        until your 60th birthday and then get the pension, or close it and take the corpus.</p>'''),
    ('''<p class="lead fs-6">Income-tax payers cannot join the scheme, amended by The Finance Ministry,
                        Government of India for the Atal Pension Yojana (APY) scheme. 5th October 2022 was deadline for
                        joining the scheme was provided for Income-tax payers. If your income is more than exemption
                        limit are required to file and pay taxes and not eligible for the Atal Pension Yojana (APY)
                        schemes.</p>''',
     '''<p class="lead fs-6">Anyone who is, or has been, an income-tax payer cannot join APY from 1 October 2022
                        (Finance Ministry notification). People younger than 18 or older than 40 also cannot join.
                        Taxpayers who joined before 1 October 2022 can continue their accounts.</p>'''),
    ('''<p class="lead fs-6">As per the guidelines for Atal Pension Yojana (APY), Subscriber can exit from
                        the APY scheme upon completion of 60 years and can get the pension. In addition, there are some
                        certain scenarios where subscriber exit from Atal Pension Yojana may happen before the
                        Subscriber attains 60 years.</p>''',
     '''<p class="lead fs-6">Normally the account runs until 60, when the pension starts. You can exit
                        voluntarily before 60, but you get back only your own contributions with the returns actually
                        earned on them, minus charges; the guaranteed pension is lost. Exit before 60 is also allowed on
                        death or a terminal illness.</p>'''),
    ('''<p class="lead fs-6">Yes, APY is open to all individuals, regardless of their employment
                        status. It is especially beneficial for those without access to formal pension schemes.</p>''',
     '''<p class="lead fs-6">Yes, if you are 18 to 40 and not an income-tax payer. Your job type does not
                        matter, and EPF members can join too. It is most useful for people without a formal pension.</p>'''),
    ('''<p class="lead fs-6">Missing contributions can lead to penalties and the suspension of
                        benefits. It's crucial to ensure timely payments.</p>''',
     '''<p class="lead fs-6">A small penalty is added for each month the contribution is late, and it is
                        collected with the overdue amount at the next debit. Keep enough balance in the linked savings
                        account on the due date to avoid it.</p>'''),
    ('''<p class="lead fs-6"><strong>2. Co-contributions by the Government : </strong> Government
                        contributes 50% of the subscriber's contribution or Rs. 1000 per year / annum, for 5 years
                        period, whichever is lower.</p>''',
     '''<p class="lead fs-6"><strong>2. Co-contributions by the Government : </strong> Only subscribers who
                        joined between 1 June 2015 and 31 March 2016 (and were not taxpayers) got a government
                        co-contribution of 50% of their contribution or ₹1,000 a year, whichever was lower, for 5 years.
                        People joining now do not get it.</p>'''),
    ('''<p class="lead fs-6"><strong>2. Choose Retirement Age : </strong>Specify the age at which you
                        want to retire. Remember that the age must be between 60 and 70 years.</p>''',
     '''<p class="lead fs-6"><strong>2. Retirement Age : </strong>APY always runs until 60; you cannot pick a
                        different age. The pension starts from 60.</p>'''),
    ('''<li class="list-group-item">Not be a member of any statutory social security scheme.
                                </li>''',
     '''<li class="list-group-item">Not be an income-tax payer (rule from 1 October 2022).
                                </li>'''),
]
s = put(s, 'apy', APY_A, '    <section id="intro">')
s = put_faq(s, APY_FAQ)
s = fix(s, FIX_APY)
s = s.replace('Why Use a Atal Pension Yojana nvestment Calculator?', 'Why Use an Atal Pension Yojana Calculator?')
s = s.replace('the monthly contributionrequired to', 'the monthly contribution required to')
# full chart: add the missing age-40 row (from the same script data)
if '<td>40</td>\n                                            <td>20</td>' not in s:
    r40 = ''.join(f'\n                                            <td>{v}</td>' for v in
                  ['40', '20'] + [f'{CHART[(40, p)]:,}' for p in PENS])
    k = s.index('</tbody>', s.index(AGE_TH))
    s = s[:k] + f'    <tr>{r40}\n                                        </tr>\n                                    ' + s[k:]
s = s.replace('<td>Satrting Age</td>', '<td>Starting Age</td>')
s = finish(s)
open(F, 'w', encoding='utf-8').write(s)

# =====================================================================================  KVP
F = 'kvp-calculator.html'
s = open(F, encoding='utf-8').read()
m = re.search(r'Current rate: <b>([\d.]+)% a year \(money doubles in (\d+) months\)</b> for ([A-Z][a-z]+–[A-Z][a-z]+ \d{4})', s)
R, MO, Q = float(m.group(1)), int(m.group(2)), m.group(3)
NSC = float(re.search(r'Current rate: <b>([\d.]+)% a year', open('national-savings-certificate-nsc-calculator.html', encoding='utf-8').read()).group(1))
TD5 = float(re.search(r'([\d.]+)% \(5 years\)', open('post-office-time-deposit-td-calculator.html', encoding='utf-8').read()).group(1))
YM = f'{MO // 12} years {MO % 12} months' if MO % 12 else f'{MO // 12} years'
# example maturity date for a certificate bought on 1 December of the quarter's year
qy = int(Q[-4:]); em = 12 + MO; ex = f'1 December {qy}', f'1 {["January","February","March","April","May","June","July","August","September","October","November","December"][(em - 1) % 12]} {qy + (em - 1) // 12}'
krows = ''.join(f'<tr><th scope="row" class="text-nowrap">{lakh(p) if p >= 100000 else inr(p)}</th><td><b>{inr(2 * p)}</b></td><td>{inr(p)}</td></tr>'
                for p in (10000, 50000, 100000, 500000, 1000000))
nsc5 = 100000 * (1 + NSC / 100) ** 5
KVP_A = f'''<!-- apykvp-deep:kvp -->
    <section class="my-5" id="kvp-maturity">
        <div class="container">
            <div class="row">
                <div class="col-lg-6 col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-3 px-md-5">
                            <h2 class="h3 my-3">KVP maturity table ({R:g}%, {MO} months)</h2>
                            <p class="lead fs-6">A Kisan Vikas Patra bought in {Q} doubles in {MO} months ({YM}).</p>
                            <div class="table-responsive">
                                <table class="table table-sm lead fs-6 align-middle">
                                    <thead><tr><th scope="col">Deposit</th><th scope="col">Value after {MO} months</th><th scope="col">Interest earned</th></tr></thead>
                                    <tbody>{krows}</tbody>
                                </table>
                            </div>
                            <p class="small text-muted mb-0">Interest is compounded yearly at {R:g}% and paid only at maturity. Example: a certificate bought on {ex[0]} matures on {ex[1]}. The rate and period are fixed on the day you buy; later rate changes do not affect your certificate.</p>
                        </div>
                    </div>
                </div>
                <div class="col-lg-6 col-12">
                    {rules_card('Kisan Vikas Patra rules', [
                        '<b>Amount:</b> minimum ₹1,000, in multiples of ₹100. No maximum.',
                        '<b>PAN</b> is needed for deposits above ₹50,000. Above ₹10 lakh you must also show proof of the source of income (salary slip, bank statement, ITR and so on).',
                        '<b>Who can buy:</b> a resident adult, singly or jointly (up to 3 adults), or a guardian for a minor.',
                        '<b>Early encashment:</b> allowed after 2 years 6 months from the date of issue (earlier only on the holder\'s death or a court order), at a lower value than maturity.',
                        '<b>No Section 80C</b> deduction on the deposit.',
                        '<b>Tax:</b> the interest is taxable at your slab. You can declare it every year as it accrues, or all of it in the year of maturity. No TDS is deducted.',
                        '<b>Transfer and loans:</b> a certificate can be transferred to another person or post office in specified cases, and can be pledged as security for a loan.',
                    ], '<p class="small text-muted mb-0">Sold at post offices and designated banks. Check the latest rules with India Post before you buy.</p>')}
                </div>
            </div>
        </div>
    </section>
<!-- /apykvp-deep:kvp -->
'''
KVP_B = f'''<!-- apykvp-deep:cmp -->
    <section class="my-5" id="kvp-vs-nsc-td-fd">
        <div class="container">
            <div class="row">
                <div class="col-12">
                    <h2 class="h3 my-4">KVP vs NSC vs Post Office TD vs bank FD</h2>
                    <p class="lead fs-6">Four fixed-return options for a lump sum. Rates for {Q}.</p>
                    <div class="table-responsive">
                        <table class="table table-sm lead fs-6 align-middle">
                            <thead><tr><th scope="col"></th><th scope="col">KVP</th><th scope="col">NSC</th><th scope="col">Post Office TD (5 years)</th><th scope="col">Bank FD</th></tr></thead>
                            <tbody>
                                <tr><th scope="row">Interest</th><td>{R:g}%, compounded yearly</td><td>{NSC:g}%, compounded yearly</td><td>{TD5:g}%</td><td>Varies by bank — <a href="/bank-fd-calculator">compare banks</a></td></tr>
                                <tr><th scope="row">Term</th><td>{MO} months (doubles)</td><td>5 years</td><td>5 years</td><td>7 days to 10 years</td></tr>
                                <tr><th scope="row">₹1 lakh becomes</th><td>{inr(200000)} after {MO} months</td><td>about {inr(nsc5)} after 5 years</td><td>Interest paid out every year</td><td>Depends on rate and tenure</td></tr>
                                <tr><th scope="row">Early exit</th><td>After 2 years 6 months</td><td>Only on death or court order</td><td>After 6 months, at lower interest</td><td>Usually anytime, with a penalty</td></tr>
                                <tr><th scope="row">Section 80C</th><td>No</td><td>Yes (old tax regime)</td><td>Yes (old tax regime)</td><td>Only the 5-year tax-saver FD</td></tr>
                                <tr><th scope="row">Interest taxed</th><td>Yes, at your slab</td><td>Yes, at your slab</td><td>Yes, at your slab</td><td>Yes; TDS above the yearly limit</td></tr>
                                <tr><th scope="row">Safety</th><td colspan="3">Backed by the Government of India</td><td>Insured up to ₹5 lakh per bank (DICGC)</td></tr>
                            </tbody>
                        </table>
                    </div>
                    <ul class="lead fs-6">
                        <li><b>You want 80C under the old regime:</b> pick <a href="/national-savings-certificate-nsc-calculator">NSC</a> or the 5-year <a href="/post-office-time-deposit-td-calculator">Post Office TD</a>; KVP gives no deduction.</li>
                        <li><b>You may need the money in 3 or 4 years:</b> KVP can be encashed after 2 years 6 months, while NSC is locked for 5 years.</li>
                        <li><b>You want yearly income:</b> the Post Office TD pays interest every year; KVP and NSC pay everything at the end.</li>
                        <li><b>You want to pick any tenure:</b> a <a href="/fixed-deposit-fd-calculator">bank FD</a> is the most flexible; keep each bank under the ₹5 lakh insurance cover.</li>
                    </ul>
                </div>
            </div>
        </div>
    </section>
<!-- /apykvp-deep:cmp -->
'''
KVP_FAQ = [
    ('How much will ₹1 lakh become in Kisan Vikas Patra?',
     f'₹2 lakh. At {R:g}% a year ({Q}), a KVP doubles in {MO} months, so ₹1 lakh becomes {inr(200000)} and ₹5 lakh becomes {inr(1000000)}.'),
    ('Is PAN required for Kisan Vikas Patra?',
     'Yes, for deposits above ₹50,000. For deposits above ₹10 lakh you also need to show proof of the source of the money, such as salary slips, bank statements or an ITR.'),
    ('Which is better, KVP or NSC?',
     f'NSC pays more ({NSC:g}% vs {R:g}%) and gives a Section 80C deduction under the old tax regime, but it is locked for 5 years. KVP gives no deduction but can be encashed after 2 years 6 months. Both are backed by the Government of India and the interest on both is taxable.'),
]
FIX_KVP = [
    ('''<p class="lead fs-6">Investments made in KVP are <strong>not eligible for tax deductions under
                            Section 80C</strong> of the <strong>Income Tax Act</strong>. However, the interest earned is
                        taxable, making it a tax-efficient investment option.</p>''',
     '''<p class="lead fs-6">Investments made in KVP are <strong>not eligible for tax deductions under
                            Section 80C</strong> of the <strong>Income Tax Act</strong>, and the interest earned is
                        taxable at your slab rate.</p>'''),
    ('''Return amount is taxable but
                        exemption available from TDS / Tax Deducted at Source after the maturity period on the amount of
                        return.''',
     '''Return amount is taxable, although
                        no TDS / Tax Deducted at Source is cut from it.'''),
    ('''<p class="lead fs-6"><strong>Taking Advantage of Tax Benefits: </strong>KVP offers tax benefits
                        under Section 80C of the Income Tax Act, which allows investors to claim deductions on their
                        investments. By using a KVP investment calculator, investors can ensure that they take full
                        advantage of these tax benefits.</p>''',
     '''<p class="lead fs-6"><strong>Planning for Tax: </strong>KVP gives no Section 80C deduction and its
                        interest is taxable. Knowing the interest in advance helps you plan the tax; if you want 80C, compare
                        with <a href="/national-savings-certificate-nsc-calculator">NSC</a>.</p>'''),
    ('''<p class="lead fs-6">There is no minimum investment amount for KVP, making it accessible to all.
                        However, there is no maximum limit on the investment amount, allowing you to invest according to
                        your financial goals.</p>''',
     '''<p class="lead fs-6">The minimum is ₹1,000, in multiples of ₹100. There is no maximum limit, but PAN is
                        needed above ₹50,000 and proof of income source above ₹10 lakh.</p>'''),
    ('''<p class="lead fs-6">No, the interest rates for Kisan Vikas Patra can change, and it's essential
                        to stay updated on the latest rates before investing.</p>''',
     '''<p class="lead fs-6">The rate for new certificates is reviewed every quarter, but the rate on the day
                        you buy is fixed for your certificate until it matures.</p>'''),
    ('''<p class="lead fs-6">Yes, the interest amount earned from Kisan Vikas Patra is taxable. However, it
                        remains a tax-efficient investment option for many individuals.</p>''',
     '''<p class="lead fs-6">Yes, at your slab rate. You can show it every year as it accrues or all at once
                        in the year of maturity. No TDS is deducted, so include it in your return yourself.</p>'''),
    # calculator: tenure was a stale 10.25 years; maturity is exactly double the deposit
    ('let a = parseInt(p * (Math.pow((1 + r / 100), y)));', 'let a = 2 * p; // KVP pays exactly double the deposit at maturity'),
]
s = put(s, 'kvp', KVP_A, '    <section id="intro">')
s = put(s, 'cmp', KVP_B, '    <section id="conclusion">')
s = put_faq(s, KVP_FAQ)
s = fix(s, FIX_KVP)
s = re.sub(r'id="dage" value="[\d.]+"', f'id="dage" value="{MO / 12:.4f}"', s, count=1)
s = re.sub(r'(<h3 class="fs-6">Kisan Vikas Patra double in how many months\?</h3>\s*<p class="lead fs-6">).*?</p>',
           lambda m: m.group(1) + f'<strong>{MO} months ({YM})</strong> at the {Q} rate of {R:g}%. For example, ₹10,000 invested in KVP returns ₹20,000 at maturity.</p>',
           s, count=1, flags=re.S)
s = finish(s)
open(F, 'w', encoding='utf-8').write(s)
print('APY chart', len(CHART), 'cells; KVP', R, MO, Q, 'NSC', NSC, 'TD5', TD5)
