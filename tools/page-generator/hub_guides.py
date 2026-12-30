"""'How to choose' guides for the six English category hubs built by p_hubs.py.

Each guide: a short intro, a 'Which calculator do I need?' list, an optional comparison table and three FAQs.
p_hubs.py puts the guide in the hub's content section (below the card list) and adds the FAQs to the hub's
visible FAQ, so base.page() writes them into the FAQPage markup too. Links are root-relative and every
target must exist (checked at build time).

Tax slabs, deduction caps and other limits are not written as numbers here: they change each Budget and are
kept in the calculators. Small-savings rates in the Post Office table are read from each calculator's
'Current rate: <b>...</b>' line (written by tools/add-rate-check.py); a missing line prints 'see calculator'.
"""
import os, re

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
MODIFIED = '2026-12-30'  # dateModified for the hubs that carry a guide


def a(slug, text):
    assert os.path.exists(os.path.join(REPO, slug + '.html')), slug
    return f'<a href="/{slug}">{text}</a>'


def rate(slug):
    """(short rate, quarter) from the calculator page's rate-check line, or ('see calculator', '')."""
    p = os.path.join(REPO, slug + '.html')
    m = re.search(r'Current rate: <b>([^<]*)</b> for ([^.]+)\.', open(p, encoding='utf-8').read()) if os.path.exists(p) else None
    if not m:
        return 'see calculator', ''
    nums = re.findall(r'(\d+(?:\.\d+)?)%', m.group(1))
    if not nums:
        return 'see calculator', m.group(2)
    lo, hi = min(nums, key=float), max(nums, key=float)
    return (f'{lo}%' if lo == hi else f'{lo}%–{hi}% by tenure'), m.group(2)


def table(caption, head, rows, note='', hide=()):
    """At most four columns; columns whose index is in `hide` are hidden on phones."""
    assert len(head) <= 4
    hc = lambda i: ' class="d-none d-sm-table-cell"' if i in hide else ''
    th = ''.join(f'<th scope="col"{hc(i)}>{h}</th>' for i, h in enumerate(head))
    tr = '\n'.join('                            <tr>' + ''.join(
        (f'<th scope="row">{c}</th>' if i == 0 else f'<td{hc(i)}>{c}</td>') for i, c in enumerate(r)) + '</tr>' for r in rows)
    out = f'''                    <div class="table-responsive">
                        <table class="table table-sm align-middle">
                            <caption class="small">{caption}</caption>
                            <thead><tr>{th}</tr></thead>
                            <tbody>
{tr}
                            </tbody>
                        </table>
                    </div>
'''
    return out + (f'                    <p class="small text-muted">{note}</p>\n' if note else '')


def po_table():
    rows, quarter = [], ''
    for slug, name, best, paid in [
        ('post-office-monthly-income-scheme-mis-calculator', 'MIS', 'Steady monthly income from a lump sum', 'Every month'),
        ('senior-citizens-savings-scheme-scss-calculator', 'SCSS', 'Retired people who want regular income', 'Every quarter'),
        ('post-office-time-deposit-td-calculator', 'Time Deposit', 'Parking a lump sum for a fixed term', 'Every year'),
        ('post-office-rd-calculator', 'RD', 'Saving a fixed amount every month', 'Compounded, paid at maturity'),
        ('national-savings-certificate-nsc-calculator', 'NSC', 'A fixed-term certificate with a tax angle (old regime)', 'Compounded, paid at maturity'),
        ('kvp-calculator', 'KVP', 'Doubling a lump sum, no tax benefit', 'Compounded, paid at maturity'),
        ('ppf-calculator', 'PPF', 'Long-term, tax-free saving', 'Compounded yearly, locked in'),
        ('sukanya-samriddhi-yojana-ssy-calculator', 'Sukanya Samriddhi', "A daughter's education and marriage", 'Compounded yearly, locked in'),
    ]:
        r, q = rate(slug)
        quarter = quarter or q
        rows.append((a(slug, name), best, r, paid))
    cap = f'Post Office schemes at a glance{" (rates for " + quarter + ")" if quarter else ""}'
    return table(cap, ['Scheme', 'Best for', 'Rate', 'Interest paid'], rows, hide=(3,),
                 note='Rates are read from each calculator, which shows the source and the date it was last checked. '
                      'The government resets them every quarter, so open the calculator before you invest.')


def decide(items):
    li = '\n'.join(f'                        <li><b>{q}</b> {link}</li>' for q, link in items)
    return f'''                    <h3>Which calculator do I need?</h3>
                    <ul>
{li}
                    </ul>
'''


GUIDES = {
    'loan-emi-calculators': dict(
        h='How to choose the right loan calculator',
        intro='Every loan calculator here uses the same EMI formula; what changes is the typical rate, tenure and the extras '
              'each loan type carries. Start with the question you are trying to answer, then pick the calculator below.',
        decide=[('What will my monthly EMI be for any loan?', a('emi-calculator-online', 'EMI Calculator')),
                ('Can I afford a home loan, and what does prepaying save?', a('home-loan-emi-calculator', 'Home Loan EMI Calculator')),
                ('How much will a car loan really cost?', a('car-loan-emi-calculator', 'Car Loan EMI Calculator')),
                ('Is a personal loan worth it for this expense?', a('personal-loan-emi-calculator', 'Personal Loan EMI Calculator')),
                ('How much interest on a simple, non-EMI loan between family or friends?', a('simple-interest-calculator', 'Simple Interest Calculator')),
                ('How fast does unpaid credit-card or loan interest grow?', a('compound-interest-calculator', 'Compound Interest Calculator'))],
        table=lambda: table('Home, car and personal loans compared', ['Loan', 'Security', 'Usual tenure', 'Rates'],
                            [(a('home-loan-emi-calculator', 'Home loan'), 'The property', 'Longest', 'Lowest of the three'),
                             (a('car-loan-emi-calculator', 'Car loan'), 'The car', 'Medium', 'In between'),
                             (a('personal-loan-emi-calculator', 'Personal loan'), 'None', 'Shortest', 'Highest')], hide=(3,)),
        after='<p><b>EMI versus tenure:</b> a longer tenure lowers the EMI but raises the total interest, often by a lot on a home loan. '
              'Pick the shortest tenure whose EMI still leaves room for savings and emergencies. <b>Prepayment</b> works best early in the loan, '
              'when most of each EMI is interest; the home loan calculator shows how much a part-payment cuts the interest and the tenure.</p>',
        faqs=[('Should I reduce the EMI or the tenure after a prepayment?',
               'Reducing the tenure usually saves more interest, because the loan is cleared sooner. Reduce the EMI instead if the monthly '
               'payment feels tight. Try both in the <a href="/home-loan-emi-calculator">Home Loan EMI Calculator</a>.'),
              ('Why is my total interest so high when the rate looks low?',
               'Interest is charged on the outstanding balance for every month of the loan. Over a long tenure those months add up, so the '
               'total interest can come close to, or exceed, the amount borrowed.'),
              ('Is a personal loan better than a credit card balance?',
               'Usually yes: personal loan rates are normally well below credit-card interest, and the EMI ends on a fixed date. Compare the '
               'two with the <a href="/personal-loan-emi-calculator">Personal Loan EMI Calculator</a> and the '
               '<a href="/compound-interest-calculator">Compound Interest Calculator</a>.')]),

    'salary-calculators': dict(
        h='How to choose the right salary calculator',
        intro='Your offer letter shows CTC, but your bank account sees the in-hand salary. The gap is made up of employer costs, '
              'deductions and tax, and each calculator below explains one piece of it.',
        decide=[('What will I actually get each month from my CTC?', a('salary-calculator', 'Salary Calculator')),
                ('How much does a DA hike or arrears add to my pay?', a('da-calculator', 'DA Calculator')),
                ('How much of my HRA is tax-free?', a('hra-calculator', 'HRA Calculator')),
                ('How big will my PF balance be at retirement?', a('epf-calculator', 'EPF Calculator')),
                ('What gratuity will I get when I leave?', a('gratuity-calculator', 'Gratuity Calculator')),
                ('What is my unused leave worth, and is it taxed?', a('leave-encashment-calculator', 'Leave Encashment Calculator')),
                ('How much income tax comes out of my salary?', a('income-tax-calculator', 'Income Tax Calculator'))],
        table=lambda: table('Where your CTC goes', ['Part of CTC', 'In your hand?', 'Calculator'],
                            [('Basic, DA, HRA, other allowances', 'Yes, after deductions', a('salary-calculator', 'Salary')),
                             ('Employer EPF contribution', 'No, goes to your PF account', a('epf-calculator', 'EPF')),
                             ('Gratuity provision', 'No, paid when you leave', a('gratuity-calculator', 'Gratuity')),
                             ('Income tax (TDS) and professional tax', 'No, deducted every month', a('income-tax-calculator', 'Income tax'))]),
        after='<p>Basic pay drives most of the rest: DA is a percentage of basic, EPF is worked out on basic plus DA, and gratuity and '
              'leave encashment are based on your last drawn basic plus DA. A raise in basic therefore lifts all of them.</p>',
        faqs=[('Why is my in-hand salary so much lower than my CTC?',
               'CTC counts things you do not receive monthly, such as the employer EPF share and gratuity, and your pay is reduced by your '
               'own EPF share, professional tax and TDS. The <a href="/salary-calculator">Salary Calculator</a> shows each line.'),
              ('Can I claim HRA under the new tax regime?',
               'No. HRA exemption is available only under the old regime, and only if you pay rent. Check whether it tips the balance with '
               'the <a href="/old-vs-new-tax-regime-calculator">Old vs New Tax Regime Calculator</a>.'),
              ('Is gratuity part of my monthly salary?',
               'No. It is a lump sum your employer pays when you leave or retire after the qualifying years of service. The '
               '<a href="/gratuity-calculator">Gratuity Calculator</a> works it out from your last basic pay and DA.')]),

    'sip-mutual-fund-calculators': dict(
        h='How to choose the right SIP or mutual fund calculator',
        intro='These calculators answer different questions about the same money: how to put it in, how to take it out, and how to '
              'measure what it earned. None of them predicts returns; they show what a return you assume would do.',
        decide=[('What could a fixed monthly SIP grow to?', a('systematic-investment-plan-sip-return-calculator', 'SIP Calculator')),
                ('What if I raise my SIP every year with my salary?', a('step-up-sip-calculator', 'Step-up SIP Calculator')),
                ('How much SIP do I need for a goal such as a house or college?', a('goal-sip-calculator', 'Goal SIP Calculator')),
                ('I have a lump sum; what could it become?', a('lumpsum-calculator-online', 'Lumpsum Calculator')),
                ('How long will my corpus last if I withdraw monthly?', a('swp-calculator-online', 'SWP Calculator')),
                ('What yearly return did one investment earn?', a('cagr-calculator', 'CAGR Calculator')),
                ('What return did my SIPs and withdrawals earn?', a('xirr-calculator', 'XIRR Calculator')),
                ('What will today\'s goal cost in future?', a('inflation-calculator-india', 'Inflation Calculator'))],
        table=lambda: table('SIP, lump sum, step-up and SWP', ['Method', 'Money moves', 'Suits'],
                            [(a('systematic-investment-plan-sip-return-calculator', 'SIP'), 'In, same amount monthly', 'Regular income, building a habit'),
                             (a('step-up-sip-calculator', 'Step-up SIP'), 'In, rising every year', 'Salaries that grow'),
                             (a('lumpsum-calculator-online', 'Lump sum'), 'In, all at once', 'Bonus, maturity or sale proceeds'),
                             (a('swp-calculator-online', 'SWP'), 'Out, fixed amount monthly', 'Retirement income')]),
        after='<p><b>CAGR or XIRR?</b> CAGR fits a single investment with one start and one end value. As soon as money goes in or '
              'out on several dates, as with any SIP, use XIRR, which weighs each instalment by how long it was invested.</p>',
        faqs=[('Is SIP better than lump sum?',
               'Neither always wins. A lump sum invested early has more time in the market, while a SIP spreads your entry over many prices '
               'and suits a monthly income. Compare the same total with the <a href="/systematic-investment-plan-sip-return-calculator">SIP</a> '
               'and <a href="/lumpsum-calculator-online">Lumpsum</a> calculators.'),
              ('Why does my fund app show a different return from the SIP calculator?',
               'The calculator assumes one steady return every year; real returns rise and fall. To measure what you actually earned, '
               'enter your real dates and amounts in the <a href="/xirr-calculator">XIRR Calculator</a>.'),
              ('Should I adjust my goal for inflation?',
               'Yes. A goal ten years away will cost more than it does today. Find the future cost with the '
               '<a href="/inflation-calculator-india">Inflation Calculator</a>, then plan the SIP with the '
               '<a href="/goal-sip-calculator">Goal SIP Calculator</a>.')]),

    'retirement-pension-calculators': dict(
        h='How to choose the right retirement calculator',
        intro='Retirement planning has two halves: building a corpus while you work, and turning it into income once you stop. '
              'Start with the big number, then look at each scheme that feeds it.',
        decide=[('How big a corpus do I need, and how much should I save monthly?', a('retirement-calculator', 'Retirement Calculator')),
                ('What pension and lump sum could NPS give me?', a('national-pension-system-nps-calculator', 'NPS Calculator')),
                ('Should my extra savings go to NPS, PPF or EPF?', a('nps-vs-ppf-vs-epf-calculator', 'NPS vs PPF vs EPF Calculator')),
                ('What will my PF balance be at retirement?', a('epf-calculator', 'EPF Calculator')),
                ('I work in the unorganised sector; what pension can I lock in?', a('apy-calculator', 'Atal Pension Yojana Calculator')),
                ('I have retired; how much quarterly income can SCSS pay?', a('senior-citizens-savings-scheme-scss-calculator', 'SCSS Calculator')),
                ('How much gratuity and leave encashment will I receive?', a('gratuity-calculator', 'Gratuity') + ' and ' + a('leave-encashment-calculator', 'Leave Encashment')),
                ('How long will my corpus last with monthly withdrawals?', a('swp-calculator-online', 'SWP Calculator'))],
        table=lambda: table('NPS, PPF and EPF compared', ['Scheme', 'Returns', 'Who can join', 'Access to money'],
                            [(a('national-pension-system-nps-calculator', 'NPS'), 'Market-linked', 'Most Indian citizens', 'Mostly at 60, part as pension'),
                             (a('ppf-calculator', 'PPF'), 'Fixed by government each quarter', 'Any resident individual', 'Long lock-in, partial withdrawals later'),
                             (a('epf-calculator', 'EPF'), 'Declared each year', 'Salaried employees', 'At retirement, some early withdrawals')], hide=(2,)),
        after='<p>Many people use more than one: EPF through work, PPF for safe tax-free growth, and NPS for market exposure. '
              'At retirement, SCSS and an SWP from your corpus can turn savings into a monthly or quarterly income.</p>',
        faqs=[('How much do I need to retire?',
               'It depends on your expenses, inflation, the age you stop working and how long the money must last. The '
               '<a href="/retirement-calculator">Retirement Calculator</a> works out the corpus and the monthly saving needed to reach it.'),
              ('Is Atal Pension Yojana the same as NPS?',
               'No. APY promises a fixed monthly pension chosen when you join and is meant for unorganised-sector workers who do not pay income tax; NPS '
               'returns depend on the market. See the <a href="/apy-calculator">APY Calculator</a> for the contribution your age needs.'),
              ('Can I invest in SCSS and NPS together?',
               'Yes, they are separate schemes. NPS builds the corpus while you work; SCSS is for senior citizens who want a safe, regular '
               'payout after retirement. Check the current SCSS payout in the <a href="/senior-citizens-savings-scheme-scss-calculator">SCSS Calculator</a>.')]),

    'tax-calculators': dict(
        h='How to choose the right tax calculator',
        intro='Most tax questions come down to three things: how much tax you owe, which regime keeps more of it with you, and when it '
              'must be paid. The calculators below use the current year\'s rules, so you never need to look up slabs or limits yourself.',
        decide=[('How much income tax will I pay this year?', a('income-tax-calculator', 'Income Tax Calculator')),
                ('Old or new regime: which saves me more?', a('old-vs-new-tax-regime-calculator', 'Old vs New Tax Regime Calculator')),
                ('How much more can I invest under 80C, and does it help?', a('80c-tax-saving-calculator', '80C Tax Saving Calculator')),
                ('Do I need to pay advance tax, and by which dates?', a('advance-tax-calculator', 'Advance Tax Calculator')),
                ('How much of my HRA is exempt?', a('hra-calculator', 'HRA Calculator') + ', then ' + a('rent-receipt-generator', 'Rent Receipt Generator')),
                ('How much TDS will be cut from my payment?', a('tds-calculator', 'TDS Calculator')),
                ('What tax is due on shares, funds or property I sold?', a('capital-gain-tax-calculator', 'Capital Gain Tax Calculator')),
                ('How much GST is in a price?', a('gst-calculator', 'GST Calculator'))],
        table=lambda: table('Old and new regime in plain words', ['', 'Old regime', 'New regime'],
                            [('Slab rates', 'Higher', 'Lower'),
                             ('Deductions such as 80C', 'Allowed', 'Mostly not allowed'),
                             ('HRA exemption', 'Allowed', 'Not allowed'),
                             ('Suits', 'Large rent, home loan or 80C savings', 'Few deductions, simpler filing')]),
        after='<p>If you are salaried, your employer deducts TDS based on the regime you declare, so run the regime comparison before '
              'you submit your declaration. If you have business income, rent or capital gains, check advance tax too: unpaid '
              'instalments attract interest.</p>',
        faqs=[('Which regime should I choose?',
               'It depends on how much you can claim in deductions. Enter your income and deductions in the '
               '<a href="/old-vs-new-tax-regime-calculator">Old vs New Tax Regime Calculator</a>; it shows the tax under both and the cheaper one.'),
              ('Do I need to pay advance tax if my employer deducts TDS?',
               'Only if tax on your other income, such as interest, rent or capital gains, takes what you still owe above the threshold. '
               'The <a href="/advance-tax-calculator">Advance Tax Calculator</a> tells you if you do and how much is due by each instalment date.'),
              ('Are capital gains taxed like salary?',
               'No. Gains have their own rates depending on what you sold and how long you held it. The '
               '<a href="/capital-gain-tax-calculator">Capital Gain Tax Calculator</a> separates short-term and long-term gains for you.')]),

    'post-office-scheme-calculators': dict(
        h='How to choose the right Post Office scheme',
        intro='All Post Office small savings schemes are backed by the Government of India, so the choice is about how you want the '
              'money to work: regular income, a fixed term, monthly saving or a long-term goal.',
        decide=[('I want monthly income from a lump sum.', a('post-office-monthly-income-scheme-mis-calculator', 'MIS Calculator')),
                ('I am retired and want a safe quarterly payout.', a('senior-citizens-savings-scheme-scss-calculator', 'SCSS Calculator')),
                ('I want to lock a lump sum for one to five years.', a('post-office-time-deposit-td-calculator', 'Time Deposit Calculator')),
                ('I want to save a fixed amount every month.', a('post-office-rd-calculator', 'Post Office RD Calculator')),
                ('I want a five-year certificate that can save tax.', a('national-savings-certificate-nsc-calculator', 'NSC Calculator')),
                ('When will my money double?', a('kvp-calculator', 'KVP Calculator')),
                ('I want long-term, tax-free savings.', a('ppf-calculator', 'PPF Calculator')),
                ('I am saving for my daughter.', a('sukanya-samriddhi-yojana-ssy-calculator', 'Sukanya Samriddhi Calculator')),
                ('I hold a Mahila Samman certificate; what will it pay?', a('mahila-samman-savings-certificate-mssc-calculator', 'MSSC Calculator'))],
        table=po_table,
        after='<p>Comparing with a bank? The ' + a('bank-fd-calculator', 'Bank FD Calculator') + ' and '
              + a('bank-rd-calculator', 'Bank RD Calculator') + ' show the same deposit at bank rates.</p>',
        faqs=[('Which Post Office scheme gives the highest return?',
               'Rates change every quarter, and the schemes with the highest rates usually come with conditions such as age, a long lock-in '
               'or being for a girl child. Use the table above, then check the current rate on the scheme\'s own calculator.'),
              ('Which Post Office schemes save income tax?',
               'PPF, NSC, Sukanya Samriddhi, SCSS and the five-year Time Deposit qualify for the 80C deduction under the old regime only; '
               'MIS, KVP and RD do not. See whether it helps you with the <a href="/80c-tax-saving-calculator">80C Tax Saving Calculator</a>.'),
              ('Is interest from Post Office schemes taxable?',
               'Yes for most of them: interest from MIS, SCSS, Time Deposit, RD, NSC and KVP is added to your income. PPF and Sukanya '
               'Samriddhi interest is tax-free. Check your total tax with the <a href="/income-tax-calculator">Income Tax Calculator</a>.')]),
}


def guide_html(slug):
    g = GUIDES[slug]
    return (f'''                    <h2 id="how-to-choose">{g['h']}</h2>
                    <p>{g['intro']}</p>
''' + decide(g['decide']) + g['table']() + f'''                    {g['after']}
''')


def guide_faqs(slug):
    return GUIDES[slug]['faqs']


def set_modified(path):
    """Stamp a guide hub with MODIFIED: Article dateModified, article:modified_time and the visible 'Updated' line."""
    import datetime
    h = open(path, encoding='utf-8').read()
    d = datetime.date.fromisoformat(MODIFIED)
    h = re.sub(r'("@type": "Article".*?"dateModified": ")[^"]*(")', rf'\g<1>{MODIFIED}T10:00:00+05:30\2', h, count=1, flags=re.S)
    h = re.sub(r'(<meta property="article:modified_time" content=")[^"]*(")', rf'\g<1>{MODIFIED}T10:00:00+05:30\2', h, count=1)
    h = re.sub(r'<time datetime="[^"]*">Updated [^<]*</time>', f'<time datetime="{MODIFIED}">Updated {d.day} {d.strftime("%B %Y")}</time>', h, count=1)
    open(path, 'w', encoding='utf-8').write(h)
