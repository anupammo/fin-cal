"""Deeper Post Office TD and RD pages: maturity tables, rules, comparisons and extra FAQs.

Rates come only from the pages' own rate-check lines (TD, RD, plus MIS and NSC for the comparison), so every
number here moves with them. Both pages are legacy static HTML. Idempotent: re-running replaces the blocks
between the <!-- potdrd-deep:* --> markers (and the /* potdrd-deep:js */ block in the TD calculator script).

Run, then:  python3 tools/sync-faq-schema.py --fix post-office-time-deposit-td-calculator.html
"""
import json, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
TD = 'post-office-time-deposit-td-calculator.html'
RD = 'post-office-rd-calculator.html'
MOD = '2026-12-27'


def read(p):
    return open(p, encoding='utf-8').read()


td_line = re.search(r'Current rate: <b>([^<]*)</b> for ([A-Z][a-z]+–[A-Z][a-z]+ \d{4})', read(TD))
TDR = {int(y): float(r) for r, y in re.findall(r'([\d.]+)% \((\d) years?\)', td_line.group(1))}
assert sorted(TDR) == [1, 2, 3, 5], TDR
Q = td_line.group(2)
RDR = float(re.search(r'Current rate: <b>([\d.]+)% a year \(5-year RD\)', read(RD)).group(1))
MIS = float(re.search(r'Current rate: <b>([\d.]+)%', read('post-office-monthly-income-scheme-calculator.html')).group(1))
NSC = float(re.search(r'Current rate: <b>([\d.]+)%', read('national-savings-certificate-nsc-calculator.html')).group(1))


def inr(n):
    n = int(round(n)); s = str(n)
    if len(s) <= 3:
        return '₹' + s
    head, tail = s[:-3], s[-3:]
    head = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', head)
    return '₹' + head + ',' + tail


def lakh(n):
    return f'₹{n / 100000:g} lakh'


yrs = lambda n: f'{n} year' + ('s' if n > 1 else '')
eff = lambda r: (1 + r / 400) ** 4 - 1           # quarterly compounding, paid once a year
pay = lambda p, n: round(p * eff(TDR[n]))        # yearly payout, rounded to the rupee (as the calculator shows)


def rd_value(p, r, n=60):                        # same as the page's calculator: each instalment compounds quarterly
    return sum(p * (1 + r / 400) ** (4 * (n - k + 1) / 12) for k in range(1, n + 1))


def put(s, tag, block, anchor):
    s = re.sub(rf'<!-- potdrd-deep:{tag} -->.*?<!-- /potdrd-deep:{tag} -->\n', '', s, flags=re.S)
    assert anchor in s, anchor
    return s.replace(anchor, block + anchor, 1)


def common(s):
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{MOD}T10:00:00+05:30"', s)
    return s


# ---------------------------------------------------------------- TD page
td_rows = ''.join(
    f'<tr><th scope="row" class="text-nowrap">{lakh(p)}</th><td>{yrs(n)} <span class="small text-muted text-nowrap">({TDR[n]:g}%)</span></td>'
    f'<td>{inr(pay(p, n))}</td><td class="d-none d-sm-table-cell">{inr(pay(p, n) * n)}</td>'
    f'<td class="d-none d-sm-table-cell">{eff(TDR[n]) * 100:.2f}%</td><td class="d-none d-sm-table-cell">{inr(p + pay(p, n) * n)}</td></tr>'
    for p in (100000, 500000, 1000000) for n in (1, 2, 3, 5))
TD_A = f'''<!-- potdrd-deep:td-table -->
    <section class="my-5" id="td-maturity">
        <div class="container">
            <div class="row">
                <div class="col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-4 px-md-5">
                            <h2 class="h3 my-3">Post Office TD interest table ({Q})</h2>
                            <p class="lead fs-6">What ₹1 lakh, ₹5 lakh and ₹10 lakh earn in a 1, 2, 3 and 5-year Post Office Time Deposit at
                                {TDR[1]:g}%, {TDR[2]:g}%, {TDR[3]:g}% and {TDR[5]:g}%. The interest is paid to you every year and the deposit comes back at maturity.</p>
                            <div class="table-responsive">
                                <table class="table table-sm lead fs-6 align-middle">
                                    <thead><tr><th scope="col">Deposit</th><th scope="col">Term (rate)</th><th scope="col">Interest each year</th><th scope="col" class="d-none d-sm-table-cell">Total interest</th>
                                    <th scope="col" class="d-none d-sm-table-cell">Effective yearly rate</th><th scope="col" class="d-none d-sm-table-cell">Total received</th></tr></thead>
                                    <tbody>{td_rows}</tbody>
                                </table>
                            </div>
                            <p class="small text-muted mb-0">How this is worked out: the TD rate is compounded every quarter but paid once a year, so the
                                interest each year = deposit × [(1 + rate ÷ 4)<sup>4</sup> − 1], rounded to the rupee. Total interest = that yearly amount × the number
                                of years, because each year's interest is paid out rather than added to the deposit. If you reinvest it (for example in an RD),
                                you earn a little more. The rate is fixed for the whole term at the rate on the day you open the account.</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
<!-- /potdrd-deep:td-table -->
'''
TD_B = f'''<!-- potdrd-deep:td-rules -->
    <section class="mt-5" id="td-rules">
        <div class="container">
            <div class="row">
                <div class="col-12">
                    <h2 class="h4 mb-3">Post Office TD rules at a glance</h2>
                    <ul class="lead fs-6">
                        <li><b>Deposit:</b> at least ₹1,000, then in multiples of ₹100. There is no maximum.</li>
                        <li><b>Account:</b> single, or joint with up to 3 adults. A guardian can open one for a minor.</li>
                        <li><b>Terms and rates ({Q}):</b> 1 year {TDR[1]:g}%, 2 years {TDR[2]:g}%, 3 years {TDR[3]:g}%, 5 years {TDR[5]:g}%.</li>
                        <li><b>Interest:</b> paid once a year. You can have it credited automatically to your Post Office savings account, or use it to fund a <a href="/post-office-rd-calculator">Post Office RD</a>.</li>
                        <li><b>Tax saving:</b> only the 5-year TD qualifies for Section 80C (up to ₹1.5 lakh a year), and only under the old tax regime.</li>
                        <li><b>Closing early:</b> not allowed in the first 6 months. Between 6 and 12 months you get only the Post Office savings account rate.
                            After 1 year, interest is paid at a reduced rate, lower than your TD rate. Check the exact deduction at the post office before you close.</li>
                        <li><b>Tax on interest:</b> the interest is taxable at your slab rate every year, and TDS can apply when it crosses the yearly limit.</li>
                    </ul>
                </div>
            </div>
        </div>
    </section>
<!-- /potdrd-deep:td-rules -->
'''
TD_C = f'''<!-- potdrd-deep:td-compare -->
    <section class="mt-5" id="td-vs-fd-mis-nsc">
        <div class="container">
            <div class="row">
                <div class="col-12">
                    <h2 class="h4 mb-3">Post Office TD vs bank FD vs MIS vs NSC</h2>
                    <p class="lead fs-6">Four safe places for a lump sum. They differ in how the interest reaches you and how it is taxed.</p>
                    <div class="table-responsive">
                        <table class="table table-sm lead fs-6 align-middle">
                            <thead><tr><th scope="col"></th><th scope="col">Post Office TD</th><th scope="col">Bank FD</th><th scope="col">Post Office MIS</th><th scope="col">NSC</th></tr></thead>
                            <tbody>
                                <tr><th scope="row">Interest ({Q})</th><td>{TDR[1]:g}–{TDR[5]:g}%</td><td>Varies by bank — <a href="/bank-fd-calculator">compare banks</a></td><td>{MIS:g}%</td><td>{NSC:g}%</td></tr>
                                <tr><th scope="row">Term</th><td>1, 2, 3 or 5 years</td><td>7 days to 10 years</td><td>5 years</td><td>5 years</td></tr>
                                <tr><th scope="row">Interest paid</th><td>Every year</td><td>Monthly, quarterly or at maturity</td><td>Every month</td><td>At maturity (added back each year)</td></tr>
                                <tr><th scope="row">Limit</th><td>No maximum</td><td>No maximum</td><td>₹9 lakh single, ₹15 lakh joint</td><td>No maximum</td></tr>
                                <tr><th scope="row">Section 80C (old regime)</th><td>5-year TD only</td><td>5-year tax-saver FD only</td><td>No</td><td>Yes</td></tr>
                                <tr><th scope="row">Safety</th><td>Government of India</td><td>Insured up to ₹5 lakh per bank (DICGC)</td><td>Government of India</td><td>Government of India</td></tr>
                            </tbody>
                        </table>
                    </div>
                    <ul class="lead fs-6">
                        <li><b>You want yearly income and a short term:</b> a 1 to 3-year TD.</li>
                        <li><b>You want monthly income:</b> <a href="/post-office-monthly-income-scheme-calculator">Post Office MIS</a>.</li>
                        <li><b>You want to save tax and don't need the interest now:</b> a 5-year TD or <a href="/national-savings-certificate-nsc-calculator">NSC</a>.</li>
                        <li><b>You want any tenure, or a bank that pays more:</b> a <a href="/bank-fd-calculator">bank FD</a>; check the <a href="/fixed-deposit-fd-calculator">FD calculator</a>.</li>
                    </ul>
                </div>
            </div>
        </div>
    </section>
<!-- /potdrd-deep:td-compare -->
'''
TD_FAQ = [
    (f'How much interest will I get on ₹1 lakh in a Post Office TD?',
     f'At {Q} rates, ₹1 lakh earns {inr(pay(100000, 1))} a year in a 1-year TD, {inr(pay(100000, 3))} a year in a 3-year TD and '
     f'{inr(pay(100000, 5))} a year in a 5-year TD ({inr(pay(100000, 5) * 5)} over 5 years). The interest is paid once a year.'),
    (f'Is the 5-year Post Office TD better than the shorter terms?',
     f'It pays the most ({TDR[5]:g}% against {TDR[1]:g}% for 1 year) and is the only TD that qualifies for Section 80C under the old tax regime. '
     f'But you cannot close it in the first 6 months, and closing it early lowers the interest you get.'),
    (f'How is Post Office TD interest calculated?',
     f'The rate is compounded every quarter and paid once a year, so the yearly interest is deposit × [(1 + rate ÷ 4)^4 − 1]. '
     f'At {TDR[5]:g}% that works out to about {eff(TDR[5]) * 100:.2f}% a year.'),
]


def faq_p(qa):
    return ''.join(f'                    <p>{q}</p>\n                    <p class="lead fs-6">{a}</p>\n' for q, a in qa)


TD_JS = '''        /* potdrd-deep:js */
        var TD_RATES = %s; // from the rate-check line above; there is no 4-year TD
        function tdRate(n) { return TD_RATES[n] || TD_RATES[5]; }
        function dispTime() {
            var el = document.getElementById("fd_idur");
            if (el.value == 4) el.value = 5;
            document.getElementById("dur-disp").innerHTML = el.value;
            document.getElementById("fd_roi").value = tdRate(+el.value);
            document.getElementById("age-disp").innerHTML = tdRate(+el.value);
        }

        function fdCalc() {
            dispTime();
            var fdtoti = +document.getElementById("fd_toti").value, n = +document.getElementById("fd_idur").value, r = tdRate(n);
            // Compounded quarterly, paid out once a year (India Post method)
            var yearly = Math.round(fdtoti * (Math.pow(1 + r / 400, 4) - 1)), totint = yearly * n, mamnt = fdtoti + totint;
            function f(x) { return '₹' + Math.round(x).toLocaleString('en-IN'); }
            var tblVal = "<tbody><tr><td>Total Investment</td><th class='text-end'>" + f(fdtoti) + "</th></tr><tr><td>Interest each year (" + r + "%%)</td><th class='text-end'>" + f(yearly) +
                "</th></tr><tr><td>Total Interest (" + n + (n > 1 ? " years" : " year") + ")</td><th class='text-end'>" + f(totint) + "</th></tr><tr><td>Total received</td><th class='text-end'>" + f(mamnt) + "</th></tr></tbody>";
            document.getElementById("myTbl").innerHTML = tblVal;
            if (window.tdChart) window.tdChart.destroy();
            window.tdChart = new Chart("myChart", {
                type: "pie",
                data: { labels: ["Total Investment", "Total Interest"], datasets: [{ backgroundColor: ["#03a9f4", "#f50057"], data: [fdtoti, totint] }] },
                options: { legend: { display: true }, title: { display: true } }
            });
        }
        /* /potdrd-deep:js */''' % json.dumps({str(k): v for k, v in TDR.items()})

s = read(TD)
s = put(s, 'td-table', TD_A, '    <section class="mt-5" id="intro">')
s = put(s, 'td-rules', TD_B, '    <section class="mt-5" id="open">')
s = put(s, 'td-compare', TD_C, '    <section class="mt-5" id="open">')
s = re.sub(r'\n*<!-- potdrd-deep:faq -->.*?<!-- /potdrd-deep:faq -->\n', '\n', s, flags=re.S)
i = s.index('<section class="mt-5" id="faqs">')
k = s.index('                </div>\n            </div>\n            <div class="row">', i)
s = s[:k] + '<!-- potdrd-deep:faq -->\n' + faq_p(TD_FAQ) + '<!-- /potdrd-deep:faq -->\n' + s[k:]
s, nj = re.subn(r'        /\* potdrd-deep:js \*/.*?/\* /potdrd-deep:js \*/|        function dispTime\(\) \{.*?(?=\n    </script>\n    <script src="app.js"></script>)',
                lambda m: TD_JS, s, count=1, flags=re.S)
assert nj == 1
s = re.sub(r'value="[\d.]+" id="fd_roi"', f'value="{TDR[3]}" id="fd_roi"', s)
s = re.sub(r'id="age-disp">[\d.]+<', f'id="age-disp">{TDR[3]}<', s)
s = re.sub(r'<time pubdate="pubdate" datetime="[\d-]+">Modified : [^<]*</time>',
           '<time pubdate="pubdate" datetime="2026-12-27">Modified : Dec 27, 2026</time>', s)
open(TD, 'w', encoding='utf-8').write(common(s))

# ---------------------------------------------------------------- RD page
rd_rows = ''.join(
    f'<tr><th scope="row">{inr(p)}</th><td>{inr(p * 60)}</td><td>{inr(rd_value(p, RDR) - p * 60)}</td><td><b>{inr(rd_value(p, RDR))}</b></td></tr>'
    for p in (500, 1000, 2000, 5000, 10000))
RD_A = f'''<!-- potdrd-deep:rd-table -->
                    <h2 id="rd-maturity">Post Office RD maturity table ({RDR:g}%, 5 years)</h2>
                    <p>What a fixed monthly deposit grows to after 60 instalments at {RDR:g}%, the rate for {Q}. These are the same
                        figures the calculator above shows.</p>
                    <div class="table-responsive"><table class="table table-sm align-middle">
                        <thead><tr><th scope="col">Monthly deposit</th><th scope="col">Total deposited</th><th scope="col">Interest</th><th scope="col">Maturity</th></tr></thead>
                        <tbody>{rd_rows}</tbody>
                    </table></div>
                    <p class="small text-muted">Each instalment earns {RDR:g}% compounded every quarter for the months it stays in the account
                        (the first for 60 months, the last for one), rounded to the rupee. Paying late or missing instalments lowers the amount.</p>
<!-- /potdrd-deep:rd-table -->
'''
RD_B = f'''<!-- potdrd-deep:rd-rules -->
                    <h2 id="rd-rules">Post Office RD rules in detail</h2>
                    <ul>
                        <li><b>Deposit:</b> at least ₹100 a month, then in multiples of ₹10. No maximum.</li>
                        <li><b>Due date:</b> pay by the 15th if the account was opened between the 1st and 15th, otherwise by the end of the month. You can also pay instalments in advance.</li>
                        <li><b>Term:</b> 5 years (60 instalments). At maturity you can extend it once for another 5 years.</li>
                        <li><b>Missed instalments:</b> each late month brings a small default fee. After 4 missed instalments in a row the account is
                            discontinued; you can revive it within 2 months by paying the missed deposits and the fee. Check the current fee at the post office.</li>
                        <li><b>Loan:</b> after 1 year (12 instalments) you can borrow up to 50% of the balance.</li>
                        <li><b>Closing early:</b> allowed after 3 years, but you then get the Post Office savings account rate instead of the RD rate. Check the exact amount at the post office before you close.</li>
                        <li><b>Tax:</b> no Section 80C benefit on the deposits, and the interest is taxable at your slab rate.</li>
                    </ul>

                    <h2 id="rd-vs-bank-sip">Post Office RD vs bank RD vs SIP</h2>
                    <div class="table-responsive"><table class="table table-sm align-middle">
                        <thead><tr><th scope="col"></th><th scope="col">Post Office RD</th><th scope="col">Bank RD</th><th scope="col">SIP (mutual fund)</th></tr></thead>
                        <tbody>
                            <tr><th scope="row">Return</th><td>{RDR:g}% fixed ({Q})</td><td>Fixed; varies by bank</td><td>Not fixed; moves with the market</td></tr>
                            <tr><th scope="row">Term</th><td>5 years</td><td>Usually 6 months to 10 years</td><td>Any; stop when you like</td></tr>
                            <tr><th scope="row">Safety</th><td>Government of India</td><td>Insured up to ₹5 lakh per bank (DICGC)</td><td>Can fall in value</td></tr>
                            <tr><th scope="row">Tax</th><td>Interest at your slab</td><td>Interest at your slab; TDS can apply</td><td>Capital gains tax when you sell</td></tr>
                        </tbody>
                    </table></div>
                    <p>For a sure amount on a fixed date, an RD is simpler. For goals 7 or more years away, an equity SIP has historically
                        grown more, with ups and downs along the way. Compare with the <a href="/rd-calculator">RD calculator</a>, the
                        <a href="/bank-rd-calculator">bank RD calculator</a> and the <a href="/systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</p>
<!-- /potdrd-deep:rd-rules -->
'''
RD_FAQ = [
    ('How much will ₹1,000 a month in Post Office RD give after 5 years?',
     f'About {inr(rd_value(1000, RDR))} at {RDR:g}%, on deposits of ₹60,000, so around {inr(rd_value(1000, RDR) - 60000)} of interest.'),
    ('What happens if I miss a Post Office RD instalment?',
     'You pay the missed deposit with a small default fee. After 4 missed instalments the account is discontinued, but you can revive it within 2 months. Check the current fee at your post office.'),
    ('Can I take a loan against my Post Office RD?',
     'Yes. After 1 year (12 instalments) you can borrow up to 50% of the balance, and repay it in one go or in instalments before the RD matures.'),
]

s = read(RD)
# The page's older short "Rules to remember" list overlaps the detailed rules below; its two extra points live in RD_B now.
s = re.sub(r'                    <h2>Rules to remember</h2>\n\s*<ul>.*?</ul>\n\n?', '', s, count=1, flags=re.S)
s = put(s, 'rd-rules', RD_B, '                    <h2>Related calculators</h2>')
s = put(s, 'rd-table', RD_A, '<!-- potdrd-deep:rd-rules -->')
s = re.sub(r'<!-- potdrd-deep:faq -->.*?<!-- /potdrd-deep:faq -->\n', '', s, flags=re.S)
anchor = '                    <p class="small text-muted mt-5">Disclaimer'
assert anchor in s
s = s.replace(anchor, '<!-- potdrd-deep:faq -->\n' + ''.join(f'                    <h3>{q}</h3>\n                    <p>{a}</p>\n' for q, a in RD_FAQ)
              + '<!-- /potdrd-deep:faq -->\n' + anchor, 1)
# The RD page's visible FAQ uses <h3>/<p>, which sync-faq-schema.py does not read, so update its FAQPage markup here.
m = re.search(r'(<script type="application/ld\+json">\n)(\{\n  "@context": "https://schema.org",\n  "@type": "FAQPage".*?)(\n    </script>)', s, re.S)
d = json.loads(m.group(2))
names = {q for q, _ in RD_FAQ}
d['mainEntity'] = [e for e in d['mainEntity'] if e['name'] not in names] + [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in RD_FAQ]
s = s[:m.start(2)] + json.dumps(d, ensure_ascii=False, indent=2) + s[m.end(2):]
s = re.sub(r'<time datetime="[\d-]+">Updated [^<]*</time>', '<time datetime="2026-12-27">Updated 27 December 2026</time>', s)
open(RD, 'w', encoding='utf-8').write(common(s))
print('TD', TDR, 'RD', RDR, 'MIS', MIS, 'NSC', NSC, Q)
