"""Deeper interest and deposit pages (English): FD, RD, savings (SB), the three bank calculators, compound interest,
simple interest and inflation. Worked tables, rules, comparisons, cross-links, FAQs, fixes to wrong text and fixes to
the calculators' own scripts.

Every number is computed here with the same method as the page's own calculator script:
  FD   (fixed-deposit-fd-calculator, bank-fd-calculator)  P x (1 + r/400)^(4 x years)        quarterly compounding
       monthly payout P x ((1 + r/400)^(1/3) - 1), quarterly payout P x r/400              (bank-fd-calculator)
  RD   (rd-calculator, bank-rd-calculator)  R x ((1 + r/400)^(4t) - 1) / (1 - (1 + r/400)^(-1/3))
       (bank-rd-calculator adds each month's instalment x (1 + r/400)^(months left / 3): the same number)
  SB   (sb-calculator, bank-savings-interest-calculator)  balance x ((1 + r/400)^4 - 1) a year
  Compound  P x (1 + r/n)^(n x years)    Simple  P x r x years / 100    Inflation  amount / (1 + i)^years
Interest and inflation rates in the tables are examples or assumptions, never a bank's current rate.

fd-calculator.html is a redirect stub to fixed-deposit-fd-calculator (canonical there); it is left alone.
The three bank-*-calculator pages are built by p_bankhub.py; this script adds English blocks after that build
(the same approach as invest_deep.py for generated pages), so it must run after p_bankhub.py.

Calculator fixes (legacy pages):
  all     result table had broken markup (<th>..</td>, </td</tr>) and unformatted numbers; every Calculate click
          stacked a new pie chart on the old one; sliders only updated on release; nothing showed until Calculate
  RD      "Total Investment" was one year of instalments whatever the tenure, so interest was overstated
  compound  "Quarterly" option compounded 3 times a year instead of 4; rate slider moved in whole percent only
  inflation  value in today's money used amount x (1 - i)^years; the right formula is amount / (1 + i)^years
  FD, SB  deposit/balance slider stopped at ₹1 lakh (now ₹10 lakh)

Idempotent: blocks sit between <!-- interest-deep:* --> markers and are replaced on every run; text fixes match
only the old text. Ends by running tools/sync-faq-schema.py --fix on the legacy pages; the generated pages'
FAQPage JSON-LD is rebuilt here from their visible <h3>/<p> FAQ.

  python3 tools/page-generator/interest_deep.py
"""
import html, json, os, re, subprocess, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

FD_F, RD_F, SB_F = 'fixed-deposit-fd-calculator.html', 'rd-calculator.html', 'sb-calculator.html'
CI_F, SI_F, INF_F = 'compound-interest-calculator.html', 'simple-interest-calculator.html', 'inflation-calculator-india.html'
BFD_F, BRD_F, BSB_F = 'bank-fd-calculator.html', 'bank-rd-calculator.html', 'bank-savings-interest-calculator.html'
LEGACY = (FD_F, RD_F, SB_F, CI_F, SI_F, INF_F)
MODIFIED = '2026-12-31T10:00:00+05:30'
TAG = 'interest-deep'
WARN = []


# ---------------------------------------------------------------- formatting
def inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


def lakh(n):
    return inr(n) if n < 1e5 else f'₹{n / 1e5:g} lakh'


def pct(x, d=2):
    return f'{x:.{d}f}%'


# ---------------------------------------------------------------- the calculators' own maths
def fd(p, r, y):                       # maturity, quarterly compounding
    return p * (1 + r / 400) ** (4 * y)


def fd_int(p, r, y):                   # fixed-deposit-fd-calculator rounds the interest
    return round(p * ((1 + r / 400) ** (4 * y) - 1))


def fd_yield(r):                       # interest in one year on ₹1, quarterly compounding
    return (1 + r / 400) ** 4 - 1


def rd(m, r, y):
    i = r / 400
    return m * ((1 + i) ** (4 * y) - 1) / (1 - (1 + i) ** (-1 / 3))


def rd_months(m, r, n):                # bank-rd-calculator's loop (n months)
    return sum(m * (1 + r / 400) ** (4 * (n - k + 1) / 12) for k in range(1, n + 1))


def comp(p, r, n, y):
    return p * (1 + r / 100 / n) ** (n * y)


def simple(p, r, y):
    return p * r * y / 100


def real(p, i, y):
    return p / (1 + i / 100) ** y


assert abs(rd(10000, 7, 5) - rd_months(10000, 7, 60)) < 0.01


# ---------------------------------------------------------------- shared HTML pieces
EX = '<b>Example rates only</b> — not any bank\'s current rate. Type your bank\'s rate into the calculator.'
TDS = ('Banks deduct <b>10% TDS</b> (section 194A) once your FD and RD interest from one bank crosses <b>₹50,000</b> in a financial year '
       '(<b>₹1 lakh</b> for senior citizens aged 60 and above). Without a PAN the rate is 20%. If your total income is below the taxable limit, '
       'give the bank Form 15G (below 60) or Form 15H (60 and above) at the start of each financial year. TDS is only an advance: the interest is '
       'taxed at your slab rate when you file your return, and any extra TDS comes back as a refund. See the <a href="/tds-calculator">TDS calculator</a>.')
DICGC = ('Deposits in a bank are insured by DICGC, a subsidiary of the Reserve Bank of India, up to <b>₹5 lakh per depositor per bank</b>, '
         'principal and interest together. Keep larger savings spread across banks.')
SENIOR = 'Most banks add about <b>0.50% a year</b> for depositors aged 60 and above; check the senior-citizen column of your bank\'s rate card.'


def table(head, rows, hide=(), cls='table table-sm small align-middle mb-1'):
    hc = lambda i: ' class="d-none d-sm-table-cell"' if i in hide else ''
    th = ''.join(f'<th scope="col"{hc(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td{hc(i)}>{c}</td>')
                                  for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="table-responsive"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ul(items, cls='lead fs-6'):
    return (f'<ul class="{cls}">' if cls else '<ul>') + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def p(t, cls='lead fs-6'):
    return f'<p class="{cls}">{t}</p>' if cls else f'<p>{t}</p>'


def note(t):
    return f'<p class="small text-muted mb-0">{t}</p>'


def card(h, *body, hc='h4'):
    inner = '\n'.join(f'                        {b}' for b in body)
    return (f'                    <div class="card shadow border-0 my-4"><div class="card-body px-3 px-md-5">\n'
            f'                        <h2 class="{hc} my-3">{h}</h2>\n{inner}\n'
            f'                    </div></div>\n')


def section(tag, sid, cards):
    return (f'<!-- {TAG}:{tag} -->\n    <section class="my-5" id="{sid}">\n        <div class="container">\n'
            f'            <div class="row">\n                <div class="col-12">\n{"".join(cards)}'
            f'                </div>\n            </div>\n        </div>\n    </section>\n<!-- /{TAG}:{tag} -->\n')


def gen_block(tag, parts):
    """Generated pages: plain headings inside the existing .ng-content column."""
    return f'<!-- {TAG}:{tag} -->\n' + ''.join(f'                    {x}\n' for x in parts) + f'<!-- /{TAG}:{tag} -->\n'


def links(items, lead='Related calculators'):
    return p(f'<b>{lead}:</b> ' + ' · '.join(f'<a href="{u}">{t}</a>' for u, t in items if os.path.exists(u.lstrip('/') + '.html')))


KEEP_FD = [('/sbi-fd-calculator', 'SBI FD'), ('/pnb-fd-calculator', 'PNB FD'), ('/bob-fd-calculator', 'Bank of Baroda FD'),
           ('/boi-fd-calculator', 'Bank of India FD'), ('/ubi-fd-calculator', 'Union Bank FD')]
KEEP_RD = [(u.replace('-fd-', '-rd-'), t.replace(' FD', ' RD')) for u, t in KEEP_FD]
KEEP_SB = [(u.replace('-fd-', '-sb-'), t.replace(' FD', ' savings')) for u, t in KEEP_FD]


# ---------------------------------------------------------------- page edits
def strip(s):
    s = re.sub(rf'\n<!-- {TAG}:faq -->.*?<!-- /{TAG}:faq -->(?=\n)', '', s, flags=re.S)
    return re.sub(rf'<!-- {TAG}:(?!js )[\w-]+ -->.*?<!-- /{TAG}:(?!js )[\w-]+ -->\n', '', s, flags=re.S)


def before_section(s, needle, block, f):
    """Insert block before the <section> that contains needle."""
    i = s.find(needle)
    if i < 0:
        WARN.append(f'{f}: anchor not found: {needle[:60]}'); return s
    k = s.rfind('    <section', 0, i)
    return s[:k] + block + s[k:]


def fix(s, f, pat, new, flags=re.S):
    """Replace old text (regex). Warn only when neither the old text nor the new text is there."""
    s2, n = re.subn(pat, new if callable(new) else lambda m: new, s, flags=flags)
    if not n:
        probe = new if isinstance(new, str) else ''
        probe = re.sub(r'<[^>]+>', '', probe)[:50]
        if probe and probe not in re.sub(r'<[^>]+>', '', s):
            WARN.append(f'{f}: text not found: {pat[:70]}')
    return s2


def faq_answer(s, f, q, a):
    """Replace the visible answer to question q (legacy <p>q</p><p class="lead fs-6">a</p> markup)."""
    return fix(s, f, rf'(<p>{re.escape(q)}</p>\s*<p class="lead fs-6">).*?(</p>)', lambda m: m.group(1) + a + m.group(2))


def legacy_faq(s, f, qa):
    i = s.index('id="faqs"')
    k = s.index('\n                </div>\n            </div>\n        </div>\n    </section>', i)
    body = ''.join(f'                    <p>{q}</p>\n                    <p class="lead fs-6">{a}</p>\n' for q, a in qa)
    return s[:k] + f'\n<!-- {TAG}:faq -->\n' + body + f'<!-- /{TAG}:faq -->' + s[k:]


def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).replace(' ,', ',').replace(' .', '.').strip()


def gen_faq(s, qa):
    i = s.index('<h2 id="faq">')
    k = s.index('                    <p class="small text-muted mt-5">Disclaimer', i)
    body = ''.join(f'                    <h3>{html.escape(q, quote=False)}</h3>\n                    <p>{a}</p>\n' for q, a in qa)
    s = s[:k] + f'<!-- {TAG}:faq -->\n' + body + f'<!-- /{TAG}:faq -->\n' + s[k:]
    seg = re.sub(r'<!--.*?-->', '', s[i:s.index('</section>', i)], flags=re.S)
    pairs = [(clean(q), clean(a)) for q, a in re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', seg, re.S)]
    m = next(m for m in re.finditer(r'(<script type="application/ld\+json">\n)(.*?)(\n    </script>)', s, re.S) if '"FAQPage"' in m.group(2))
    d = json.loads(m.group(2))
    d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]
    return s[:m.start(2)] + json.dumps(d, indent=2, ensure_ascii=False) + s[m.end(2):]


def check_dupes(f, s):
    i = s.find('id="faqs"') if f in LEGACY else s.find('<h2 id="faq">')
    seg = re.sub(r'<!--.*?-->', '', s[i:s.index('</section>', i)], flags=re.S)
    qs = [re.sub(r'^(q\s*:\s*|\d+\.\s*)', '', clean(q).lower()) for q in re.findall(r'<(?:p|h3)>(.*?\?)</(?:p|h3)>', seg, re.S)]
    d = {q for q in qs if qs.count(q) > 1}
    assert not d, (f, d)
    return len(qs)


# ---------------------------------------------------------------- calculator scripts (legacy pages)
JS_HEAD = '''        var ngChart;
        function ngr(x) { return "₹" + Math.round(x).toLocaleString("en-IN"); }
        function ngv(id) { var n = parseFloat(document.getElementById(id).value); return isFinite(n) ? n : 0; }
        function ngSet(id, t) { var e = document.getElementById(id); if (e) e.textContent = t; }
        function ngTable(rows) {
            document.getElementById("myTbl").innerHTML = "<tbody>" + rows.map(function (r) {
                return "<tr><td>" + r[0] + "</td><td class='text-end fw-bold'>" + r[1] + "</td></tr>"; }).join("") + "</tbody>";
        }
        function ngPie(labels, vals) {
            if (ngChart) ngChart.destroy();
            ngChart = new Chart("myChart", { type: "pie", data: { labels: labels, datasets: [{ backgroundColor: ["#03a9f4", "#f50057"], data: vals }] },
                options: { legend: { display: true } } });
        }
        function ngLive(ids, fn) {
            ids.forEach(function (id) { var e = document.getElementById(id); if (e) e.addEventListener("input", fn); });
        }
'''


def js_block(body):
    return (f'<!-- {TAG}:js -->\n    <script>\n{JS_HEAD}{body}    </script>\n<!-- /{TAG}:js -->\n')


JS = {
    FD_F: ('fdCalc', '''        function ngLabels() { ngSet("inv-disp", ngr(ngv("fd_toti"))); ngSet("age-disp", ngv("fd_roi") + "%"); ngSet("dur-disp", ngv("fd_idur") + " yr"); }
        function dispInv() { fdCalc(); }
        function dispROI() { fdCalc(); }
        function dispTime() { fdCalc(); }
        function fdCalc() {
            ngLabels();
            var P = ngv("fd_toti"), r = ngv("fd_roi"), y = ngv("fd_idur");
            var I = Math.round(P * (Math.pow(1 + r / 400, 4 * y) - 1)); // quarterly compounding, as banks do for cumulative FDs
            ngTable([["Total Investment", ngr(P)], ["Total Interest", ngr(I)], ["Maturity Value", ngr(P + I)]]);
            ngPie(["Total Investment", "Total Interest"], [P, I]);
        }
        ngLive(["fd_toti", "fd_roi", "fd_idur"], fdCalc);
        fdCalc();
'''),
    RD_F: ('fdCalc', '''        function ngLabels() { ngSet("inv-disp", ngr(ngv("fd_toti"))); ngSet("age-disp", ngv("fd_roi") + "%"); ngSet("dur-disp", ngv("fd_idur") + " yr"); }
        function dispInv() { fdCalc(); }
        function dispROI() { fdCalc(); }
        function dispTime() { fdCalc(); }
        function calculateMaturityValue(monthlyDeposit, annualInterestRate, compoundingFrequency, tenureInYears) {
            var i = annualInterestRate / 100 / compoundingFrequency;
            return monthlyDeposit * (Math.pow(1 + i, compoundingFrequency * tenureInYears) - 1) / (1 - Math.pow(1 + i, -1 / 3));
        }
        function fdCalc() {
            ngLabels();
            var R = ngv("fd_toti"), r = ngv("fd_roi"), y = ngv("fd_idur");
            var M = Math.round(calculateMaturityValue(R, r, 4, y)), P = R * 12 * y, I = M - P; // every instalment of the tenure
            ngTable([["Total Investment", ngr(P)], ["Total Interest", ngr(I)], ["Maturity Value", ngr(M)]]);
            ngPie(["Total Investment", "Total Interest"], [P, I]);
        }
        ngLive(["fd_toti", "fd_roi", "fd_idur"], fdCalc);
        fdCalc();
'''),
    SB_F: ('sbCalc', '''        function sbCalc() {
            var P = ngv("scroll_ti"), r = ngv("scroll_ri"), y = ngv("scroll_tm");
            var I = Math.round(P * (Math.pow(1 + r / 400, 4 * y) - 1)); // interest credited every quarter
            ngTable([["Balance", ngr(P)], ["Interest earned", ngr(I)], ["Balance with interest", ngr(P + I)]]);
            ngPie(["Balance", "Interest earned"], [P, I]);
        }
        ngLive(["scroll_ti", "amt_ti", "scroll_ri", "amt_ri", "scroll_tm", "amt_tm"], sbCalc);
        sbCalc();
'''),
    CI_F: ('vDisp', '''        var NG_FREQ = { "1": "Yearly", "2": "Half-yearly", "4": "Quarterly", "12": "Monthly" };
        function ngLabels() { ngSet("inv-disp", Math.round(ngv("p")).toLocaleString("en-IN")); ngSet("age-disp", ngv("i")); ngSet("dur-disp", ngv("t"));
            ngSet("freq-disp", NG_FREQ[document.getElementById("f").value] || ""); }
        function dispP() { vDisp(); }
        function dispI() { vDisp(); }
        function dispT() { vDisp(); }
        function dispF() { vDisp(); }
        function vDisp() {
            ngLabels();
            var P = ngv("p"), r = ngv("i") / 100, t = ngv("t"), n = parseInt(document.getElementById("f").value, 10) || 1;
            var A = Math.round(P * Math.pow(1 + r / n, n * t)), I = A - P;
            ngTable([["Total Investment", ngr(P)], ["Total Interest", ngr(I)], ["Maturity Value", ngr(A)]]);
            ngPie(["Total Investment", "Total Interest"], [P, I]);
        }
        ngLive(["p", "i", "t", "f"], vDisp);
        document.getElementById("f").addEventListener("change", vDisp);
        vDisp();
'''),
    SI_F: ('simpleInterestCalculator', '''        function ngLabels() { ngSet("inv-disp", Math.round(ngv("totinv")).toLocaleString("en-IN")); ngSet("roi-disp", ngv("emi-roi")); ngSet("dur-disp", ngv("dage")); }
        function dispInv() { simpleInterestCalculator(); }
        function dispROI() { simpleInterestCalculator(); }
        function dispTime() { simpleInterestCalculator(); }
        function simpleInterestCalculator() {
            ngLabels();
            var P = ngv("totinv"), r = ngv("emi-roi"), t = ngv("dage");
            var I = Math.round(P * r * t / 100);
            ngTable([["Principal", ngr(P)], ["Total Interest", ngr(I)], ["Total Amount", ngr(P + I)]]);
            ngPie(["Principal", "Total Interest"], [P, I]);
        }
        ngLive(["totinv", "emi-roi", "dage"], simpleInterestCalculator);
        simpleInterestCalculator();
'''),
    INF_F: ('fdCalc', '''        function ngLabels() { ngSet("inv-disp", ngr(ngv("fd_toti"))); ngSet("age-disp", ngv("fd_roi") + "%"); ngSet("dur-disp", ngv("fd_idur") + " yr"); }
        function dispInv() { fdCalc(); }
        function dispROI() { fdCalc(); }
        function dispTime() { fdCalc(); }
        function fdCalc() {
            ngLabels();
            var A = ngv("fd_toti"), i = ngv("fd_roi") / 100, y = ngv("fd_idur");
            var V = Math.round(A / Math.pow(1 + i, y)), C = Math.round(A * Math.pow(1 + i, y)); // buying power, and the future price of the same things
            ngTable([["Amount today", ngr(A)], ["Worth in today's money after " + y + " yr", ngr(V)], ["Buying power lost", ngr(A - V)], ["Cost of the same things then", ngr(C)]]);
            ngPie(["Worth in today's money", "Lost to inflation"], [V, A - V]);
        }
        ngLive(["fd_toti", "fd_roi", "fd_idur"], fdCalc);
        fdCalc();
'''),
}


def set_js(s, f):
    fn, body = JS[f]
    block = js_block(body)
    if f'<!-- {TAG}:js -->' in s:
        return re.sub(rf'<!-- {TAG}:js -->.*?<!-- /{TAG}:js -->\n', lambda m: block, s, count=1, flags=re.S)
    m = re.search(r'(    <!-- Optional JavaScript; choose one of the two! -->\n)?    <script>\n(?:(?!</script>).)*?function '
                  + re.escape(fn) + r'\((?:(?!</script>).)*?</script>\n', s, re.S)
    if not m:
        WARN.append(f'{f}: calculator script not found'); return s
    return s[:m.start()] + block + s[m.end():]


# ---------------------------------------------------------------- FD (fixed-deposit-fd-calculator)
FD_RATES, FD_YRS = (6.0, 6.5, 7.0, 7.5, 8.0), (1, 3, 5, 10)
FD_P = 100000
ex_r = 7.0
freq = [('Yearly (once a year)', 1), ('Half-yearly', 2), ('Quarterly — what banks use', 4), ('Monthly', 12)]
FD_FREQ_ROWS = [[n, inr(comp(FD_P, ex_r, k, 5)), inr(comp(FD_P, ex_r, k, 5) - FD_P), pct(((1 + ex_r / 100 / k) ** k - 1) * 100)] for n, k in freq]
FD_FREQ_ROWS.append(['None (simple interest, interest paid out)', inr(FD_P + simple(FD_P, ex_r, 5)), inr(simple(FD_P, ex_r, 5)), pct(ex_r)])
PAY_P, PAY_Y = 500000, 5
q_pay = PAY_P * ex_r / 400
m_pay = PAY_P * ((1 + ex_r / 400) ** (1 / 3) - 1)
cum = fd(PAY_P, ex_r, PAY_Y)


def tds_need(lim, r):
    return round(lim / fd_yield(r), -3)


def tds_rows():
    return [[pct(r, 1), inr(tds_need(50000, r)), inr(tds_need(100000, r))] for r in (6.0, 6.5, 7.0, 7.5, 8.0)]


SEN_P, SEN_Y = 500000, 5
sen_a, sen_b = fd(SEN_P, 7.0, SEN_Y), fd(SEN_P, 7.5, SEN_Y)

FD_A = section('a', 'fd-examples', [
    card(f'FD maturity on {lakh(FD_P)} at example rates',
         p('What ₹1 lakh grows to with interest added every quarter (a cumulative FD), worked out the same way as the calculator above.'),
         table(['Rate'] + [f'{y} year{"s" if y > 1 else ""}' for y in FD_YRS],
               [[pct(r, 1)] + [inr(FD_P + fd_int(FD_P, r, y)) for y in FD_YRS] for r in FD_RATES], hide=(4,)),
         note(f'Maturity = deposit × (1 + rate ÷ 400)<sup>4 × years</sup>, rounded to the rupee. For any other amount, scale in proportion: ₹5 lakh is five times these figures. {EX}')),
    card('How often interest is added changes the result',
         p(f'{lakh(FD_P)} for 5 years at an example {ex_r:g}% a year. The rate is the same in every row; only the compounding changes.'),
         table(['Interest added', 'Maturity', 'Interest', 'Yearly yield'], FD_FREQ_ROWS, hide=(3,)),
         note('Yearly yield is what the rate works out to over one full year after compounding. Bank FDs of 6 months and more compound every quarter, '
              'which is why a bank may quote a 7% FD with an "annualised yield" of about ' + pct(fd_yield(ex_r) * 100) + '.')),
    card('Cumulative FD or a payout FD?',
         p(f'Same {lakh(PAY_P)} for {PAY_Y} years at an example {ex_r:g}%:'),
         table(['Option', 'What you receive', f'Interest in {PAY_Y} years'],
               [['Cumulative (interest added to the FD)', f'{inr(cum)} at maturity', inr(cum - PAY_P)],
                ['Quarterly payout', f'{inr(q_pay)} every quarter', inr(q_pay * 4 * PAY_Y)],
                ['Monthly payout', f'{inr(m_pay)} every month', inr(m_pay * 12 * PAY_Y)]]),
         note('With a payout FD you get your deposit back at maturity. Paid-out interest does not compound, so the total is lower than a cumulative FD; '
              'monthly payout is a little less than a third of the quarterly payout because the bank pays it earlier.')),
])

FD_B = section('b', 'fd-tds', [
    card('TDS on FD interest',
         p(TDS),
         p('TDS depends on the interest, not the deposit. This is roughly how large a 1-year FD at one bank can be before its interest reaches the limit:'),
         table(['Example rate', 'Below 60 (₹50,000 limit)', '60 and above (₹1 lakh limit)'], tds_rows()),
         note('Deposit = limit ÷ one year\'s interest per rupee (quarterly compounding), rounded to the nearest ₹1,000. All your FDs and RDs at the same bank count together. ' + EX)),
    card('Senior citizens',
         p(SENIOR + f' On {lakh(SEN_P)} for {SEN_Y} years, an example {7.0:g}% grows to {inr(sen_a)}; at {7.5:g}% it becomes {inr(sen_b)} — {inr(sen_b - sen_a)} more.'),
         ul(['TDS starts only above ₹1 lakh of interest a year from one bank, and Form 15H can stop it if your tax on total income is nil.',
             'Under the old tax regime, section 80TTB lets people aged 60 and above deduct up to ₹50,000 a year of interest from deposits (FD, RD and savings together). The new regime has no such deduction.',
             'For a fixed quarterly income, compare a quarterly-payout FD with the <a href="/senior-citizens-savings-scheme-scss-calculator">Senior Citizens Savings Scheme</a>.']),
    ),
    card('Is an FD safe?',
         p(DICGC),
         p('Interest on an FD is taxed at your slab rate in both the old and the new tax regime. Only a 5-year tax-saver FD qualifies for section 80C (old regime), and it cannot be closed before 5 years.')),
    card('Compare banks and other deposits',
         links([('/bank-fd-calculator', 'Bank FD calculator (11 banks)')] + KEEP_FD, 'Bank FD pages'),
         links([('/rd-calculator', 'RD calculator'), ('/post-office-time-deposit-td-calculator', 'Post Office TD calculator'),
                ('/compound-interest-calculator', 'Compound interest calculator'), ('/inflation-calculator-india', 'Inflation calculator (real return)'),
                ('/senior-citizens-savings-scheme-scss-calculator', 'SCSS calculator'), ('/tds-calculator', 'TDS calculator'),
                ('/bank-deposit-calculators', 'All bank and deposit calculators')])),
])

FD_FAQ = [
    ('How much will ₹1 lakh grow to in an FD in 5 years?',
     f'At an example 7% with quarterly compounding, ₹1 lakh becomes about {inr(FD_P + fd_int(FD_P, 7, 5))} in 5 years (interest {inr(fd_int(FD_P, 7, 5))}). '
     f'At 6.5% it becomes {inr(FD_P + fd_int(FD_P, 6.5, 5))}. Use your bank\'s actual rate in the calculator.'),
    ('Which pays more: cumulative, quarterly payout or monthly payout FD?',
     f'Cumulative pays the most because interest is added to the deposit and earns interest. On ₹5 lakh for 5 years at an example 7%, cumulative interest is about '
     f'{inr(cum - PAY_P)}, quarterly payout about {inr(q_pay * 20)} and monthly payout about {inr(m_pay * 60)}.'),
    ('Is FD interest taxable under the new tax regime?',
     'Yes. FD interest is added to your income and taxed at your slab rate in both regimes. The 80C deduction for a 5-year tax-saver FD and the 80TTB deduction for senior citizens are available only in the old regime.'),
    ('How much can I keep in an FD without TDS?',
     f'TDS depends on interest, not on the deposit: 10% is deducted once your interest from one bank crosses ₹50,000 in a financial year (₹1 lakh for 60+). '
     f'At an example 7%, that is roughly a 1-year deposit of {inr(tds_need(50000, 7))} (or {inr(tds_need(100000, 7))} for senior citizens), counting all your deposits at that bank.'),
]


def fd_page(s, f):
    s = s.replace('min="1000" max="100000" step="500"\n                                            value="10000" id="fd_toti"',
                  'min="1000" max="1000000" step="1000"\n                                            value="100000" id="fd_toti"')
    s = re.sub(r'(id="fd_toti" onchange="dispInv\(\)">\s*<div class="row">\s*<span class="col">)1000(</span>\s*<span class="text-end col">)100000(</span>)',
               r'\g<1>₹1,000\g<2>₹10,00,000\3', s)
    s = s.replace('min="1" max="15" step=".1" value="2"\n                                            id="fd_roi"', 'min="1" max="15" step=".1" value="7"\n                                            id="fd_roi"')
    s = re.sub(r'(id="inv-disp">)10000(</label>)', r'\g<1>₹1,00,000\2', s)
    s = re.sub(r'(id="age-disp">)2(</label>)', r'\g<1>7%\2', s)
    s = re.sub(r'(id="dur-disp">)5(</label>)', r'\g<1>5 yr\2', s)
    s = s.replace('<label for="fd_toti" class="form-label">Total Investment</label>', '<label for="fd_toti" class="form-label">Deposit amount (₹)</label>')
    s = s.replace('<label for="fd_roi" class="form-label">Rate of interest</label>', '<label for="fd_roi" class="form-label">Interest rate (% a year)</label>')
    s = s.replace('<label for="fd_idur" class="form-label">Time</label>', '<label for="fd_idur" class="form-label">Period (years)</label>')
    s = fix(s, f, r'Ensuring a\s+Safe Investment: Fd are considered a safe investment option as they are backed by the government\s+of India and provide guaranteed returns\.\s+Thus can help individuals ensure that their investment is safe and secure\.',
            'Knowing what is insured: bank deposits are insured by DICGC up to ₹5 lakh per depositor per bank, so you can see how much to keep in each bank.')
    s = fix(s, f, r'<p class="lead fs-6">You can get the oppertunity to save tax.*?</p>',
            '<p class="lead fs-6">FD interest is added to your income and taxed at your slab rate, in both the old and the new tax regime. '
            'Only a <strong>5-year tax-saver FD</strong> qualifies for the <strong>section 80C</strong> deduction (up to ₹1.5 lakh a year together with your other 80C investments, old regime only), and it cannot be closed before 5 years.</p>')
    s = fix(s, f, r'<p class="lead fs-6"><strong>TDS \(Tax Deducted at Source\)</strong> benifits.*?</p>',
            '<p class="lead fs-6"><strong>TDS (Tax Deducted at Source):</strong> the bank deducts 10% once your interest from it crosses ₹50,000 in a financial year (₹1 lakh for senior citizens). '
            'If your total income is below the taxable limit, submit Form 15G (below 60) or Form 15H (60 and above) so the bank does not deduct it.</p>')
    s = fix(s, f, r'<p class="lead fs-6">Fixed Deposits are used as <strong>emergency funds</strong>.*?</p>',
            '<p class="lead fs-6">An FD can be closed before maturity if you need the money; the bank then pays the rate for the period the money actually stayed, '
            'usually less a small penalty. Most banks also give a <strong>loan or overdraft against an FD</strong>, which can be cheaper than breaking it. Ask your bank for its premature-withdrawal rules.</p>')
    if 'The calculator above uses n = 4' not in s:
        s = s.replace('(annually, semi-annually, quarterly, or monthly)\n                        <br> t = tenure of the investment (in years)',
                      '(annually, semi-annually, quarterly, or monthly)\n                        <br> t = tenure of the investment (in years)\n'
                      '                        <br> The calculator above uses n = 4 (quarterly), as banks do for cumulative FDs.')
    s = faq_answer(s, f, 'How much interest is exempted for TDS of FD?',
                   'Banks deduct TDS only when your FD and RD interest from one bank crosses ₹50,000 in a financial year (₹1 lakh for senior citizens). Below that no TDS is deducted, but the interest is still taxable income.')
    s = faq_answer(s, f, 'What is the disadvantage of FD?',
                   'The rate is fixed, so after tax and inflation the real return can be small. Breaking an FD early usually costs a penalty on the interest, and the interest is fully taxable at your slab rate.')
    s = faq_answer(s, f, 'What happens if we break FD before time?',
                   'The bank pays interest at the rate that applied to the period your money actually stayed (not the rate you booked), usually minus a small penalty. Tax-saver FDs cannot be broken before 5 years.')
    s = faq_answer(s, f, 'What are the rules for FD?',
                   'Banks offer FDs from 7 days to 10 years. The rate is fixed on the day you open the FD and depends on the tenure. You choose whether interest is added to the deposit (cumulative) or paid out monthly or quarterly. '
                   'Deposits are insured up to ₹5 lakh per bank by DICGC.')
    s = before_section(s, '<section class="mt-5" id="how-why">', FD_A, f)
    s = before_section(s, '<section class="mt-5" id="conclusion">', FD_B, f)
    return legacy_faq(s, f, FD_FAQ)


# ---------------------------------------------------------------- RD
RD_M, RD_YRS, RD_R = (1000, 2000, 5000, 10000, 25000), (1, 3, 5, 10), 7.0
RD_A = section('a', 'rd-examples', [
    card(f'RD maturity at an example {RD_R:g}%',
         p('What a fixed monthly instalment grows to, worked out the same way as the calculator above (interest compounded every quarter).'),
         table(['Every month'] + [f'{y} year{"s" if y > 1 else ""}' for y in RD_YRS],
               [[inr(m)] + [inr(rd(m, RD_R, y)) for y in RD_YRS] for m in RD_M], hide=(4,)),
         note(f'You put in instalment × 12 × years: for ₹5,000 a month over 5 years that is ₹3,00,000, and the interest is {inr(rd(5000, RD_R, 5) - 300000)}. {EX}')),
])
same = [(1, 10000), (5, 10000)]


def rd_vs_fd_rows():
    out = []
    for y, m in same:
        tot = m * 12 * y
        out.append([f'FD: {lakh(tot)} on day one, {y} yr', inr(tot), inr(fd(tot, RD_R, y)), inr(fd(tot, RD_R, y) - tot)])
        out.append([f'RD: {inr(m)} a month, {y} yr', inr(tot), inr(rd(m, RD_R, y)), inr(rd(m, RD_R, y) - tot)])
    return out


RD_B = section('b', 'rd-vs-fd', [
    card('RD or FD for the same money?',
         p(f'Same total put in, same example rate of {RD_R:g}%:'),
         table(['Plan', 'You put in', 'Maturity', 'Interest'], rd_vs_fd_rows(), hide=(1,)),
         ul(['An FD earns more on the same total because all the money works from day one. In an RD, each instalment earns only for the months left, so on average the money is invested for about half the tenure.',
             'Use an FD for money you already have. Use an RD to save from your monthly income — it builds the habit and still earns FD-like interest.',
             'Many people start an RD each year and later move the maturity amount into an FD.']),
         note(EX)),
    card('Tax, TDS and senior citizens',
         p('RD interest is taxed at your slab rate. ' + TDS),
         p(SENIOR + f' ₹5,000 a month for 5 years: {inr(rd(5000, 7.0, 5))} at an example 7.0%, {inr(rd(5000, 7.5, 5))} at 7.5%.'),
         p('Before you open an RD, check two bank rules: the charge for a missed or late instalment, and the rate you get if you close the RD early.')),
    card('Compare banks and other options',
         links([('/bank-rd-calculator', 'Bank RD calculator (11 banks)')] + KEEP_RD, 'Bank RD pages'),
         links([('/post-office-rd-calculator', 'Post Office RD calculator'), ('/fixed-deposit-fd-calculator', 'FD calculator'),
                ('/systematic-investment-plan-sip-return-calculator', 'SIP calculator (market-linked)'), ('/goal-sip-calculator', 'Goal SIP calculator'),
                ('/inflation-calculator-india', 'Inflation calculator'), ('/bank-deposit-calculators', 'All bank and deposit calculators')])),
])
RD_FAQ = [
    ('How much will ₹5,000 a month in an RD give after 5 years?',
     f'At an example 7% (compounded quarterly), about {inr(rd(5000, 7, 5))}. You put in ₹3,00,000, so the interest is about {inr(rd(5000, 7, 5) - 300000)}.'),
    ('Is an RD or an FD better for the same money?',
     f'If you already have the money, an FD earns more: ₹6 lakh in a 5-year FD at an example 7% grows to {inr(fd(600000, 7, 5))}, while ₹10,000 a month for 5 years grows to {inr(rd(10000, 7, 5))}. '
     'An RD suits saving from monthly income.'),
    ('Is TDS deducted on RD interest?',
     'Yes. RD interest counts with your FD interest at the same bank. Once the total crosses ₹50,000 in a financial year (₹1 lakh for 60+), the bank deducts 10% TDS. Form 15G/15H can stop it if your total income is below the taxable limit.'),
    ('Do senior citizens get a higher RD rate?',
     'Most banks pay depositors aged 60 and above about 0.50% a year more on RDs, as on FDs. Check the bank\'s rate card for the exact figure.'),
]


def rd_page(s, f):
    s = s.replace('<label for="fd_toti" class="form-label">Total Investment</label>', '<label for="fd_toti" class="form-label">Monthly instalment (₹)</label>')
    s = s.replace('<label for="fd_roi" class="form-label">Rate of interest</label>', '<label for="fd_roi" class="form-label">Interest rate (% a year)</label>')
    s = s.replace('<label for="fd_idur" class="form-label">Time</label>', '<label for="fd_idur" class="form-label">Period (years)</label>')
    s = re.sub(r'(<section class="mt-5")(>\s*<div class="container">\s*<div class="row">\s*<div class="col-12">\s*<h2 class="h4 mb-3">FAQ - Frequently asked questions</h2>)',
               r'\1 id="faqs"\2', s, count=1)
    s = s.replace('<p>How do I get a SB / recurring deposit account?</p>', '<p>How do I open a recurring deposit account?</p>')
    s = faq_answer(s, f, 'How do I open a recurring deposit account?',
                   'Any bank or post office where you have a savings account can open an RD, at the branch or in the bank\'s app or net banking. You need the usual KYC documents (PAN and Aadhaar or another valid ID and address proof). '
                   'The instalment is usually debited from your savings account every month. A <a href="https://www.pmjdy.gov.in/" target="_blank" rel="nofollow noopener">Jan Dhan (PMJDY)</a> account is a free basic savings account for people who do not have one.')
    s = s.replace('<p>Why is RD better than SIP?</p>', '<p>Is RD better than SIP?</p>')
    s = faq_answer(s, f, 'Is RD better than SIP?',
                   'They do different jobs. An RD pays a fixed rate and your money is not exposed to the share market; deposits are insured up to ₹5 lakh per bank by DICGC. '
                   'A SIP in a mutual fund is market-linked: it can earn more over long periods but can also fall. Banks are regulated by the RBI, mutual funds by SEBI. '
                   'Use an RD for goals in the next few years and compare a <a href="/systematic-investment-plan-sip-return-calculator">SIP</a> for longer goals.')
    s = faq_answer(s, f, 'Can I withdraw RD anytime?',
                   'You cannot take out part of an RD, but most banks let you close it early. You then get interest at a lower rate for the period the money stayed, usually minus a small penalty. Check your bank\'s premature-closure rule.')
    dup = re.compile(r'\n                    <p>What are the disadvantages of recurring deposit\?</p>\s*<p class="lead fs-6">.*?</p>', re.S)
    ms = list(dup.finditer(s))
    for m in reversed(ms[1:]):
        s = s[:m.start()] + s[m.end():]
    s = before_section(s, '<h2 class="h4 my-3">How Does a RD Calculator Work?', RD_A, f)
    s = before_section(s, '<h2 class="h4 mb-3">Free RD Calculator Conclusion:</h2>', RD_B, f)
    return legacy_faq(s, f, RD_FAQ)


# ---------------------------------------------------------------- savings account (sb-calculator)
SB_BAL, SB_R = (25000, 50000, 100000, 200000, 500000, 1000000), (2.5, 3.0, 4.0)
sb_yr = lambda b, r: b * fd_yield(r)
SB_A = section('a', 'sb-examples', [
    card('Savings account interest for one year',
         p('Interest on a balance that stays the same all year, credited every quarter — the same method as the calculator above.'),
         table(['Balance'] + [f'At {r:g}%' for r in SB_R], [[lakh(b)] + [inr(sb_yr(b, r)) for r in SB_R] for b in SB_BAL]),
         note('Banks work out savings interest on each day\'s closing balance and credit it every quarter, so a balance that goes up and down earns interest on its daily average. ' + EX)),
    card('Savings account or FD for money you do not need soon?',
         p(f'₹1 lakh for one year: about {inr(sb_yr(100000, 2.5))} in savings at an example 2.5%, against about {inr(fd(100000, 6.5, 1) - 100000)} in a 1-year FD at an example 6.5% — '
           f'{inr(round(fd(100000, 6.5, 1)) - 100000 - round(sb_yr(100000, 2.5)))} more.'),
         ul(['Keep 3–6 months of expenses in savings for emergencies.',
             'Put money you will not need for a year or more into an <a href="/fixed-deposit-fd-calculator">FD</a> or save monthly in an <a href="/rd-calculator">RD</a>.',
             'Some banks offer a sweep-in (auto FD) facility that moves the balance above a limit into an FD and brings it back when you need it; ask your bank.']),
         note(EX)),
])
cap_bal = lambda cap, r: round(cap / fd_yield(r), -3)
SB_B = section('b', 'sb-tax', [
    card('Tax on savings account interest',
         p('Savings interest is taxable income, but banks do not deduct TDS on it. Show it under "income from other sources" in your return.'),
         ul(['<b>Old tax regime, below 60:</b> section 80TTA lets you deduct up to ₹10,000 a year of savings-account interest.',
             '<b>Old tax regime, 60 and above:</b> section 80TTB lets you deduct up to ₹50,000 a year of interest from savings, FDs and RDs together (instead of 80TTA).',
             '<b>New tax regime:</b> neither deduction is available; all the interest is taxed at your slab rate.']),
         p('Balance at which a year\'s interest reaches the ₹10,000 limit of 80TTA: about ' + ', '.join(f'{inr(cap_bal(10000, r))} at {r:g}%' for r in SB_R) + '.'),
         p(DICGC)),
    card('Compare banks',
         links([('/bank-savings-interest-calculator', 'Savings interest calculator (11 banks)')] + KEEP_SB, 'Bank savings pages'),
         links([('/fixed-deposit-fd-calculator', 'FD calculator'), ('/rd-calculator', 'RD calculator'), ('/post-office-monthly-income-scheme-calculator', 'Post Office MIS calculator'),
                ('/money-hub', 'Family Money Hub (emergency fund and goals)'), ('/bank-deposit-calculators', 'All bank and deposit calculators')])),
])
SB_FAQ = [
    ('How much interest will I get on ₹1 lakh in a savings account?',
     f'At an example 2.5% a year, about {inr(sb_yr(100000, 2.5))} in a year; at 3%, about {inr(sb_yr(100000, 3))}. The bank pays it every quarter on your daily balance.'),
    ('Is TDS deducted on savings account interest?',
     'No. Banks do not deduct TDS on savings-account interest, but it is still taxable. Add it to your income when you file your return.'),
    ('How is savings account interest calculated?',
     'Interest = each day\'s closing balance × rate ÷ 365, added up and credited to the account every quarter. Money kept in the account for longer, and a higher balance, both earn more.'),
    ('How much savings interest is tax-free?',
     'Under the old tax regime, up to ₹10,000 a year under section 80TTA (below 60), or up to ₹50,000 under section 80TTB for people aged 60 and above, which also covers FD and RD interest. The new regime has no such deduction.'),
]


def sb_page(s, f):
    s = s.replace('value="2000" min="1000" max="100000" oninput="scroll_ti.value=amt_ti.value"', 'value="100000" min="1000" max="1000000" oninput="scroll_ti.value=amt_ti.value"')
    s = s.replace('min="1000" max="100000" step="500" value="2000" id="scroll_ti"', 'min="1000" max="1000000" step="1000" value="100000" id="scroll_ti"')
    s = s.replace('id="amt_ri" aria-label="Rate of interest (%)" value="2" min="1" max="15"', 'id="amt_ri" aria-label="Rate of interest (%)" value="2.5" min="1" max="15" step="0.1"')
    s = s.replace('min="1" max="15" step=".1" value="2" id="scroll_ri"', 'min="1" max="15" step=".1" value="2.5" id="scroll_ri"')
    s = s.replace('<label for="fd_toti" class="form-label">Total Investment</label>', '<label for="amt_ti" class="form-label">Balance (₹)</label>')
    s = s.replace('<label for="fd_roi" class="form-label">Rate of interest</label>', '<label for="amt_ri" class="form-label">Interest rate (% a year)</label>')
    s = s.replace('<label for="fd_idur" class="form-label">Time</label>', '<label for="amt_tm" class="form-label">Period (years)</label>')
    s = fix(s, f, r'Ensuring a Safe Investment: They are backed\s+by the government of India and provide guaranteed returns\. And the calculator can help\s+individuals ensure that their investment is safe and secure\.',
            'Knowing what is insured: savings in a bank are insured by DICGC up to ₹5 lakh per depositor per bank.')
    s = s.replace('<h2 class="h4 mb-3">Tax benefits on Fixed Deposit / FD Investments </h2>\n                    <p class="lead fs-6">You can get tax exemption',
                  '<h2 class="h4 mb-3">Tax on savings account interest</h2>\n                    <p class="lead fs-6">You can get tax exemption')
    s = fix(s, f, r'<p class="lead fs-6">You can get tax exemption on your Bank savings account interest.*?</p>',
            '<p class="lead fs-6">Savings-account interest is taxable at your slab rate; banks do not deduct TDS on it. Under the old tax regime, section 80TTA makes up to ₹10,000 a year tax-free '
            '(section 80TTB, up to ₹50,000, for people aged 60 and above). The new regime has no such deduction. You must quote your PAN for a cash deposit of more than ₹50,000 in a day.</p>')
    s = s.replace('<p>How do I get a SB / Savings Account?</p>', '<p>How do I open a savings account?</p>')
    s = faq_answer(s, f, 'How do I open a savings account?',
                   'At any bank branch, or online in many banks\' apps, with KYC documents (PAN and Aadhaar or another valid ID and address proof). A minor can have an account through a guardian. '
                   '<a href="https://www.pmjdy.gov.in/" target="_blank" rel="nofollow noopener">Jan Dhan (PMJDY)</a> accounts and basic savings accounts need no minimum balance. Post offices also offer savings accounts.')
    s = faq_answer(s, f, 'How many transactions are allowed in SB account?',
                   'Each bank sets its own number of free ATM withdrawals and branch cash transactions a month and charges for more; see your bank\'s schedule of charges. Digital payments such as UPI are usually free. '
                   'You must give your PAN for a cash deposit of more than ₹50,000 in a day.')
    s = s.replace('<p>Who Cannot open an SB account?</p>', '<p>Who can open a savings account?</p>')
    s = faq_answer(s, f, 'Who can open a savings account?',
                   'Savings accounts are meant for individuals — alone, jointly, or a minor through a guardian. A business normally uses a current account instead. Ask the bank if you are opening one for a trust, society or other organisation.')
    s = faq_answer(s, f, 'What are the rules of savings account?',
                   'Keep the minimum balance the bank asks for (zero for basic and Jan Dhan accounts) or pay a charge. Complete KYC with PAN and Aadhaar or another valid ID. '
                   'Interest is worked out on the daily balance and credited every quarter; it is taxable, but no TDS is deducted.')
    s = before_section(s, '<section class="mt-5" id="how-why">', SB_A, f)
    s = before_section(s, '<section class="mt-5" id="conclusion">', SB_B, f)
    return legacy_faq(s, f, SB_FAQ)


# ---------------------------------------------------------------- compound interest
CI_P, CI_R, CI_YRS = 100000, 8.0, (1, 5, 10, 20, 30)
CI_A = section('a', 'ci-examples', [
    card(f'{lakh(CI_P)} at an example {CI_R:g}%: simple vs compound',
         p('The same rate, with interest added once a year, every quarter or every month — worked out the same way as the calculator above.'),
         table(['Years', 'Simple interest', 'Yearly', 'Quarterly', 'Monthly'],
               [[y, inr(CI_P + simple(CI_P, CI_R, y)), inr(comp(CI_P, CI_R, 1, y)), inr(comp(CI_P, CI_R, 4, y)), inr(comp(CI_P, CI_R, 12, y))] for y in CI_YRS], hide=(3,)),
         note(f'Amount = P × (1 + r ÷ n)<sup>n × years</sup>, where n is how many times a year interest is added. Over 30 years, yearly compounding gives '
              f'{inr(comp(CI_P, CI_R, 1, 30) - CI_P - simple(CI_P, CI_R, 30))} more than simple interest. The rate is an example, not a promise of any return.')),
    card('How long does money take to double?',
         p('Rule of 72: divide 72 by the yearly rate. It is a quick check that is close for rates between about 6% and 12%.'),
         table(['Rate a year', 'Rule of 72', 'Exact (compounded yearly)'],
               [[pct(r, 0), f'{72 / r:.1f} years', f'{__import__("math").log(2) / __import__("math").log(1 + r / 100):.1f} years'] for r in (4, 6, 7, 8, 9, 10, 12)]),
         note('Exact years = log 2 ÷ log(1 + rate). With inflation you can use the same rule the other way: at 6% inflation, prices double in about 12 years.')),
])
CI_B = section('b', 'ci-india', [
    card('Where you meet compound interest in India',
         ul(['<b>Bank FDs</b> compound every quarter: see the <a href="/fixed-deposit-fd-calculator">FD calculator</a> and <a href="/bank-fd-calculator">bank FD calculator</a>.',
             '<b>Recurring deposits</b> compound every quarter on each instalment: <a href="/rd-calculator">RD calculator</a>.',
             '<b>Savings accounts</b> credit interest every quarter, and the next quarter\'s interest is worked out on the bigger balance: <a href="/sb-calculator">savings calculator</a>.',
             '<b>Mutual funds and SIPs</b> grow by compounding too, but the return is not fixed and can be negative in some years: <a href="/systematic-investment-plan-sip-return-calculator">SIP calculator</a>, <a href="/lumpsum-calculator-online">lumpsum calculator</a>.',
             '<b>Loans and credit cards</b> work against you: unpaid interest is added to what you owe and then charges interest of its own. Pay credit card bills in full.']),
         p('Compounding more often helps, but only a little: at 8% for 10 years, monthly compounding beats yearly by '
           f'{inr(comp(CI_P, CI_R, 12, 10) - comp(CI_P, CI_R, 1, 10))} on ₹1 lakh. The rate and the number of years matter far more.')),
    card('Compound interest and inflation',
         p(f'Growth that only keeps pace with prices does not make you richer. ₹1 lakh at an example 8% for 10 years becomes {inr(comp(CI_P, CI_R, 1, 10))}; with an assumed 6% inflation, that is worth about '
           f'{inr(real(comp(CI_P, CI_R, 1, 10), 6, 10))} in today\'s money. The real growth rate is (1.08 ÷ 1.06) − 1 ≈ {((1.08 / 1.06) - 1) * 100:.2f}% a year, before tax.'),
         p('Check any return against inflation with the <a href="/inflation-calculator-india">inflation calculator</a>, and see the <a href="/simple-interest-calculator">simple interest calculator</a> or <a href="/cagr-calculator">CAGR calculator</a> for the other side of the comparison.')),
])
CI_FAQ = [
    ('Q : How much will ₹1 lakh become in 10 years at 8% compound interest?',
     f'Compounded yearly, about {inr(comp(CI_P, 8, 1, 10))}; compounded quarterly, about {inr(comp(CI_P, 8, 4, 10))}; compounded monthly, about {inr(comp(CI_P, 8, 12, 10))}. With simple interest it would be ₹1,80,000.'),
    ('Q : Is quarterly compounding better than yearly?',
     f'Yes, slightly, at the same rate. 8% compounded quarterly works out to {pct(fd_yield(8) * 100)} a year, against 8.00% compounded yearly. Compare products by their yearly yield, not only the quoted rate.'),
    ('Q : How long does it take money to double with compound interest?',
     'Divide 72 by the yearly rate (rule of 72). At 8% it takes about 9 years; at 6%, about 12 years; at 12%, about 6 years.'),
    ('Q : Which compounding do bank FDs use?',
     'Indian banks compound FD and RD interest every quarter. That is why the FD and RD calculators on this site use quarterly compounding.'),
]


def ci_page(s, f):
    s = s.replace('<option value="3">Quaterly</option>', '<option value="4">Quarterly</option>')
    s = s.replace('min="0" max="15" step="1" value="5"\n                                            id="i"', 'min="0" max="15" step="0.1" value="8"\n                                            id="i"')
    s = s.replace('<span id="age-disp">5</span>%', '<span id="age-disp">8</span>%')
    s = s.replace('value="2" id="t" onchange="dispT()">\n                                                <div class="row">\n                                                    <small class="col">2</small>',
                  'value="10" id="t" onchange="dispT()">\n                                                <div class="row">\n                                                    <small class="col">1</small>')
    s = s.replace('<small id="dur-disp">2</small> year(s)', '<small id="dur-disp">10</small> year(s)')
    s = s.replace('min="1" max="15" step="1"\n                                                    value="2" id="t"', 'min="1" max="30" step="1"\n                                                    value="10" id="t"')
    s = s.replace('<small class="text-end col">15</small>\n                                                </div>\n                                            </div>\n                                        </div>\n                                        <div class="col-md-6 col-12">',
                  '<small class="text-end col">30</small>\n                                                </div>\n                                            </div>\n                                        </div>\n                                        <div class="col-md-6 col-12">')
    s = s.replace('<span id="freq-disp">1</span>', '<span id="freq-disp">Yearly</span>')
    s = re.sub(r'<label for="fd_idur" class="form-label">Time</label>', '<label for="t" class="form-label">Time</label>', s)
    s = re.sub(r'<label for="fd_idur" class="form-label">Frequency</label>', '<label for="f" class="form-label">Frequency</label>', s)
    s = fix(s, f, r'Let\'s consider a real-world example: Sarah invests \$10,000 in a savings account\s+with a 5% annual interest rate, compounded annually\. After 10 years, her investment would grow\s+to approximately \$16,386\.92\. The same scenario with simple interest would yield only \$15,000\.',
            f'Example: ₹10,000 at 5% a year, compounded yearly, grows to about {inr(comp(10000, 5, 1, 10))} in 10 years. With simple interest it would be ₹15,000.')
    s = s.replace('bonds, certificates of deposit, and even loans.', 'bonds, fixed deposits, recurring deposits and even loans.')
    s = before_section(s, '<section class="py-5" id="intro">', CI_A, f)
    s = before_section(s, '<section class="py-5" id="faqs">', CI_B, f)
    return legacy_faq(s, f, CI_FAQ)


# ---------------------------------------------------------------- simple interest
SI_P, SI_RATES, SI_YRS = 100000, (6, 8, 10, 12, 18, 24), (1, 3, 5)
SI_A = section('a', 'si-examples', [
    card(f'Simple interest on {lakh(SI_P)}',
         p('Interest only — the principal stays the same and is repaid or returned at the end. Same formula as the calculator above.'),
         table(['Rate a year'] + [f'{y} year{"s" if y > 1 else ""}' for y in SI_YRS],
               [[pct(r, 0)] + [inr(simple(SI_P, r, y)) for y in SI_YRS] for r in SI_RATES]),
         note('Simple interest = principal × rate × years ÷ 100. For part of a year use days ÷ 365: ₹1 lakh at 8% for 90 days earns '
              f'{inr(simple(SI_P, 8, 90 / 365))}. Rates are examples.')),
    card(f'Simple vs compound interest on {lakh(SI_P)} at 8%',
         table(['Years', 'Simple interest total', 'Compound (yearly) total', 'Difference'],
               [[y, inr(SI_P + simple(SI_P, 8, y)), inr(comp(SI_P, 8, 1, y)), inr(comp(SI_P, 8, 1, y) - SI_P - simple(SI_P, 8, y))] for y in (1, 3, 5, 10, 20)]),
         note('For one year both are the same. After that, compound interest pulls ahead because interest earns interest. See the <a href="/compound-interest-calculator">compound interest calculator</a>.')),
])
SI_B = section('b', 'si-india', [
    card('Rates quoted per month',
         p('Many private loans are quoted as "₹2 per hundred per month" (2 rupaye sekda). Multiply by 12 for the yearly rate:'),
         table(['Per ₹100 a month', 'Rate a year', 'Interest on ₹50,000 for a year'],
               [[('50 paise' if m < 1 else f'₹{m:g}'), pct(m * 12, 0), inr(simple(50000, m * 12, 1))] for m in (0.5, 1, 1.5, 2, 3)]),
         note('Enter the yearly rate (not the monthly one) in the calculator above. A rate that looks small per month can be very costly over a year.')),
    card('Where simple interest is used',
         ul(['<b>Payout FDs:</b> when an FD pays interest out every month or quarter, that interest does not compound, so the deposit behaves like simple interest. Compare it with a cumulative FD in the <a href="/fixed-deposit-fd-calculator">FD calculator</a>.',
             '<b>Short loans between people</b> and many informal loans are worked out as simple interest on the amount lent.',
             '<b>Bank loans such as home and personal loans</b> are different: they charge interest on the reducing balance with an EMI. Use the <a href="/emi-calculator-online">EMI calculator</a> for those.']),
         note('Check whether a loan quote is "flat" (simple interest on the full amount for the whole term) or on the reducing balance — a flat rate costs much more than the same reducing-balance rate.')),
])
SI_FAQ = [
    ('What is the simple interest on ₹1 lakh at 8% for 5 years?',
     f'₹1,00,000 × 8 × 5 ÷ 100 = {inr(simple(SI_P, 8, 5))}. You get back ₹1,40,000 in total.'),
    ('How do I convert a monthly interest rate to a yearly rate?',
     'Multiply by 12. "₹2 per hundred per month" is 2% a month, which is 24% a year in simple interest.'),
    ('How do I calculate simple interest for days?',
     f'Use the time in years as days ÷ 365. For ₹1 lakh at 8% for 90 days: 1,00,000 × 8 × 90 ÷ (100 × 365) = {inr(simple(SI_P, 8, 90 / 365))}.'),
    ('When does simple interest give the same answer as compound interest?',
     'For one year or less with interest added once a year, they are the same. For longer periods compound interest is higher, and the gap grows every year.'),
]


def si_page(s, f):
    s = s.replace('<label class="form-label">Principal Amount </label>', '<label for="totinv" class="form-label">Principal Amount </label>')
    s = s.replace('<label for="totinv" class="form-label float-end">₹', '<label class="form-label float-end">₹')
    s = s.replace('<label for="fd_toti" class="form-label">Interest Rate</label>', '<label for="emi-roi" class="form-label">Interest Rate (% a year)</label>')
    s = s.replace('<label class="form-label">Duration</label>', '<label for="dage" class="form-label">Duration (years)</label>')
    s = s.replace('min="0" max="1000000" step="50000"\n                                            value="400000" id="totinv"', 'min="10000" max="1000000" step="10000"\n                                            value="100000" id="totinv"')
    s = s.replace('<span class="fs-4" id="inv-disp">400000</span>', '<span class="fs-4" id="inv-disp">1,00,000</span>')
    s = s.replace('min="5" max="15" step=".1" value="9"\n                                            id="emi-roi"', 'min="1" max="36" step=".1" value="8"\n                                            id="emi-roi"')
    s = s.replace('<span id="roi-disp" class="fs-4">9</span>', '<span id="roi-disp" class="fs-4">8</span>')
    s = s.replace('value="10" id="dage"', 'value="5" id="dage"').replace('<span class="fs-4" id="dur-disp">10</span>', '<span class="fs-4" id="dur-disp">5</span>')
    s = re.sub(r'(id="totinv" onchange="dispInv\(\)">\s*<div class="row">\s*<span class="col">)0(</span>\s*<span class="text-end col">)1000000(</span>)', r'\g<1>₹10,000\g<2>₹10,00,000\3', s)
    s = re.sub(r'(id="emi-roi" onchange="dispROI\(\)">\s*<div class="row">\s*<span class="col">)5(</span>\s*<span class="text-end col">)15(</span>)', r'\g<1>1%\g<2>36%\3', s)
    # filler blocks with no information
    s = re.sub(r'            <div class="row">\n                <div class="col-12">\n                    <h2 class="h4 my-5">(?:Addressing Perplexity|Burstiness|Crafting a Personalized)[^<]*</h2>.*?\n            </div>\n',
               '', s, flags=re.S)
    s = faq_answer(s, f, 'Is a simple interest calculator suitable for complex financial scenarios?',
                   'Only where interest really is simple — on the original amount, not added back. For deposits that compound use the <a href="/compound-interest-calculator">compound interest calculator</a> or <a href="/fixed-deposit-fd-calculator">FD calculator</a>, and for EMI loans the <a href="/emi-calculator-online">EMI calculator</a>.')
    s = before_section(s, '<h2 class="h4 my-5">Introduction</h2>', SI_A, f)
    s = before_section(s, '<section id="conclusion">', SI_B, f)
    return legacy_faq(s, f, SI_FAQ)


# ---------------------------------------------------------------- inflation
INF_R, INF_YRS = (4, 5, 6, 7, 8), (10, 20, 30)
INF_A = section('a', 'inflation-tables', [
    card('What ₹1 lakh will be worth in today\'s money',
         p('Buying power of ₹1 lakh kept as cash (or earning nothing), at a steady <b>assumed</b> inflation rate — the same formula as the calculator above.'),
         table(['Assumed inflation'] + [f'{y} years' for y in INF_YRS], [[pct(i, 0)] + [inr(real(100000, i, y)) for y in INF_YRS] for i in INF_R]),
         note('Value in today\'s money = amount ÷ (1 + inflation)<sup>years</sup>. Inflation is never the same every year; these rates are assumptions for planning, not forecasts.')),
    card('What today\'s ₹1 lakh of expenses will cost',
         table(['Assumed inflation'] + [f'In {y} years' for y in INF_YRS], [[pct(i, 0)] + [inr(100000 * (1 + i / 100) ** y) for y in INF_YRS] for i in INF_R]),
         note('Future cost = today\'s cost × (1 + inflation)<sup>years</sup>. At an assumed 6%, prices double in about 12 years (rule of 72). '
              'Plan goals in future rupees: the <a href="/goal-sip-calculator">goal SIP calculator</a> and <a href="/retirement-calculator">retirement calculator</a> do this for you.')),
])


def real_ret(r, i, tax=0):
    return ((1 + r * (1 - tax) / 100) / (1 + i / 100) - 1) * 100


INF_B = section('b', 'real-return', [
    card('Is your deposit beating inflation?',
         p('The real return is what is left after inflation: (1 + interest rate) ÷ (1 + inflation) − 1. With an <b>assumed</b> 6% inflation:'),
         table(['Example interest rate', 'Real return before tax', 'Real return if you pay 30% tax'],
               [[pct(r, 1), pct(real_ret(r, 6), 2), pct(real_ret(r, 6, 0.30), 2)] for r in (3.0, 6.5, 7.0, 7.5, 8.0)]),
         note('Interest on savings accounts, FDs and RDs is taxed at your slab rate, so tax can turn a small positive real return negative. Rates are examples, not any bank\'s current rate. '
              'See the <a href="/fixed-deposit-fd-calculator">FD calculator</a> and <a href="/compound-interest-calculator">compound interest calculator</a>.')),
    card('Using this calculator for a goal',
         p(f'A college course that costs ₹10 lakh today will cost about {inr(1000000 * 1.06 ** 15)} in 15 years at an assumed 6% inflation, or {inr(1000000 * 1.08 ** 15)} at 8% '
           '(education costs often rise faster than general prices). Set the target in future rupees, then work out the monthly saving.'),
         ul(['Official inflation in India is measured by the Consumer Price Index (CPI), released every month by the National Statistics Office (Ministry of Statistics and Programme Implementation). Look at recent CPI figures before picking a rate here.',
             'Use a higher rate than general inflation for costs that usually rise faster, such as education and health care.']),
         note('The calculator assumes one rate for every year. Real prices move differently year to year and item to item.')),
])
INF_FAQ = [
    ('12. What will ₹1 lakh be worth after 10 years at 6% inflation?',
     f'About {inr(real(100000, 6, 10))} in today\'s money (₹1,00,000 ÷ 1.06<sup>10</sup>). In other words, you would need about {inr(100000 * 1.06 ** 10)} in 10 years to buy what ₹1 lakh buys today.'),
    ('13. How is the value in today\'s money calculated?',
     'Divide the amount by (1 + inflation rate) once for every year: amount ÷ (1 + i)<sup>years</sup>. Subtracting the inflation percentage from the amount every year gives too low a value.'),
    ('14. What is a real return?',
     f'Your return after inflation: (1 + return) ÷ (1 + inflation) − 1. An FD at an example 7% with 6% inflation has a real return of about {pct(real_ret(7, 6))} a year before tax.'),
    ('15. What inflation rate should I use for planning?',
     'Look at recent CPI inflation from official data and add some margin. Use a higher rate for things like education and medical costs, which often rise faster than general prices. Try two or three rates to see the range.'),
]


def inf_page(s, f):
    s = s.replace('<label for="fd_toti" class="form-label">Current Amount</label>', '<label for="fd_toti" class="form-label">Amount today (₹)</label>')
    s = s.replace('<label for="fd_roi" class="form-label">Inflation Rate (Year)</label>', '<label for="fd_roi" class="form-label">Inflation rate (% a year, assumed)</label>')
    s = s.replace('<label for="fd_idur" class="form-label">Time (Duration)</label>', '<label for="fd_idur" class="form-label">Years</label>')
    s = re.sub(r'(id="inv-disp">)100000(</label>)', r'\g<1>₹1,00,000\2', s)
    s = re.sub(r'(<label class="form-label fw-bold float-end" id="age-disp">)6(</label>)', r'\g<1>6%\2', s)
    s = re.sub(r'(<label class="form-label fw-bold float-end" id="dur-disp">)5(</label>)', r'\g<1>5 yr\2', s)
    s = fix(s, f, r'<p class="lead fs-6">Inflation calculators use historical price data and inflation rates to adjust.*?</p>',
            '<p class="lead fs-6">This calculator uses one yearly inflation rate that you choose. It divides the amount by (1 + rate) for each year to show what it will be worth in today\'s money, '
            'and multiplies by (1 + rate) for each year to show what the same things will cost then. Official inflation in India is measured with the Consumer Price Index (CPI).</p>')
    s = fix(s, f, r'<h3 class="h4 my-4">1\. RBI\'s Inflation Calculator</h3>\s*<p class="lead fs-6">The Reserve Bank of India offers.*?</p>',
            '<h3 class="h4 my-4">1. Official CPI data</h3>\n                    <p class="lead fs-6">The National Statistics Office (Ministry of Statistics and Programme Implementation) publishes '
            'Consumer Price Index figures every month. Use recent CPI inflation as a starting point for the rate you enter here.</p>')
    s = fix(s, f, r'<h4 class="h6 my-4">2\. Consider Treasury Inflation-Protected Securities \(TIPS\)</h4>\s*<p class="lead fs-6">TIPS are government-backed bonds.*?</p>',
            '<h4 class="h6 my-4">2. Check the real return on fixed-income savings</h4>\n                    <p class="lead fs-6">Savings accounts, FDs and RDs pay a fixed rate. '
            'Subtract inflation (and tax) from that rate before deciding where long-term money should go — see the real-return table on this page.</p>')
    s = faq_answer(s, f, '1. What causes inflation?',
                   'Prices rise when demand grows faster than supply, when costs such as fuel, food or wages go up, or when there is much more money in the economy than goods and services to buy.')
    s = faq_answer(s, f, '6. What\'s the ideal inflation rate?',
                   'It depends on the country. In India, the Reserve Bank of India sets interest-rate policy with a target for consumer price inflation; see rbi.org.in for the current target and band.')
    s = faq_answer(s, f, '7. How accurate are inflation calculators?',
                   'The maths is exact, but the answer is only as good as the rate you enter. Inflation changes from year to year, so treat the result as an estimate and try more than one rate.')
    s = before_section(s, '<section class="py-5" id="introduction">', INF_A, f)
    s = before_section(s, '<section class="py-5" id="faqs">', INF_B, f)
    return legacy_faq(s, f, INF_FAQ)


# ---------------------------------------------------------------- the three bank calculators (built by p_bankhub.py)
HUB_R = (6.0, 6.5, 7.0, 7.5, 8.0)
BFD = gen_block('a', [
    '<h2>FD maturity on ₹1 lakh at example rates</h2>',
    table(['Rate', '1 year', '3 years', '5 years'], [[pct(r, 1)] + [inr(fd(100000, r, y)) for y in (1, 3, 5)] for r in HUB_R], cls='table table-sm align-middle mb-1'),
    note('Maturity = P × (1 + r ÷ 400)<sup>4 × years</sup>, the same as the calculator. Senior citizens: add about 0.50% to the rate at most banks. ' + EX),
    f'<h2>Cumulative, quarterly or monthly payout</h2>',
    p(f'{lakh(PAY_P)} for {PAY_Y} years at an example {ex_r:g}%:', cls=''),
    table(['Option', 'You receive', f'Interest in {PAY_Y} years'],
          [['Cumulative', f'{inr(cum)} at maturity', inr(cum - PAY_P)], ['Quarterly payout', f'{inr(q_pay)} a quarter', inr(q_pay * 20)],
           ['Monthly payout', f'{inr(m_pay)} a month', inr(m_pay * 60)]], cls='table table-sm align-middle mb-1'),
    note('The calculator shows the monthly and quarterly payout for your amount and rate. Payouts do not compound, so they add up to less than a cumulative FD.'),
    '<h2>When TDS starts</h2>',
    p('TDS depends on the interest, not the deposit. Roughly how large a 1-year FD at one bank can be before its interest reaches the limit (all your FDs and RDs at that bank count together):', cls=''),
    table(['Example rate', 'Below 60 (₹50,000)', '60+ (₹1 lakh)'], tds_rows(), cls='table table-sm align-middle mb-1'),
    note('Without a PAN, TDS is 20%. Form 15G (below 60) or 15H (60+) stops TDS if your total income is below the taxable limit. See the <a href="/tds-calculator">TDS calculator</a>.'),
])
BFD_FAQ = [
    ('How much interest does ₹5 lakh earn in an FD for 3 years?',
     f'At an example 7% compounded quarterly, about {inr(fd(500000, 7, 3) - 500000)} (maturity {inr(fd(500000, 7, 3))}). At 6.5% it is about {inr(fd(500000, 6.5, 3) - 500000)}. Pick your bank above and type its current rate.'),
    ('Which earns more: monthly payout or cumulative FD?',
     f'Cumulative, because the interest stays in the FD and earns interest. On ₹5 lakh for 5 years at an example 7%: about {inr(cum - PAY_P)} cumulative, against {inr(m_pay * 60)} from monthly payouts.'),
    ('At what deposit does TDS start on FD interest?',
     f'It depends on the rate: TDS starts when interest from one bank crosses ₹50,000 a year (₹1 lakh for 60+). At an example 7%, that is a deposit of roughly {inr(tds_need(50000, 7))} ({inr(tds_need(100000, 7))} for senior citizens).'),
]
BRD = gen_block('a', [
    '<h2>RD maturity at an example 7%</h2>',
    table(['Every month', '1 year', '3 years', '5 years'], [[inr(m)] + [inr(rd_months(m, 7, 12 * y)) for y in (1, 3, 5)] for m in (1000, 2000, 5000, 10000, 25000)],
          cls='table table-sm align-middle mb-1'),
    note('Each instalment earns quarterly-compounded interest for the months it stays, the same as the calculator. ' + EX),
    '<h2>RD or FD for the same money?</h2>',
    table(['Plan (example 7%)', 'You put in', 'Maturity'],
          [['FD: ₹6 lakh on day one, 5 yr', '₹6,00,000', inr(fd(600000, 7, 5))], ['RD: ₹10,000 a month, 5 yr', '₹6,00,000', inr(rd_months(10000, 7, 60))]],
          cls='table table-sm align-middle mb-1'),
    p('An FD earns more on the same total because all the money is invested from day one; in an RD each instalment earns only for the months left. '
      'Use an RD to save from monthly income and an FD for money you already have.', cls=''),
    note('RD interest counts with your FD interest at the same bank for TDS (10% above ₹50,000 a year, ₹1 lakh for 60+). See the <a href="/rd-calculator">RD calculator</a> for any tenure in whole years.'),
])
BRD_FAQ = [
    ('How much will ₹5,000 a month in an RD give after 5 years?',
     f'At an example 7%, about {inr(rd_months(5000, 7, 60))}; you put in ₹3,00,000, so the interest is about {inr(rd_months(5000, 7, 60) - 300000)}. Type your bank\'s rate above for its figure.'),
    ('Is an RD better than an FD?',
     f'Not for money you already have: ₹6 lakh in a 5-year FD at an example 7% gives {inr(fd(600000, 7, 5))}, while ₹10,000 a month for 5 years gives {inr(rd_months(10000, 7, 60))}. An RD is for saving a fixed amount every month.'),
    ('Is TDS deducted on RD interest?',
     'Yes, together with FD interest at the same bank: 10% once the total crosses ₹50,000 in a financial year (₹1 lakh for 60+). Form 15G/15H can stop it if your income is below the taxable limit.'),
]
BSB = gen_block('a', [
    '<h2>Savings interest for one year at example rates</h2>',
    table(['Balance', 'At 2.5%', 'At 3%', 'At 4%'], [[lakh(b)] + [inr(sb_yr(b, r)) for r in SB_R] for b in SB_BAL], cls='table table-sm align-middle mb-1'),
    note('Interest on a steady balance, credited every quarter — the same method as the calculator. ' + EX),
    '<h2>When the 80TTA limit runs out</h2>',
    p('Under the old tax regime, up to ₹10,000 of savings interest a year is tax-free (80TTA, below 60). A steady balance reaches that limit at about '
      + ', '.join(f'{inr(cap_bal(10000, r))} at {r:g}%' for r in SB_R)
      + '. People aged 60 and above use 80TTB instead: ₹50,000 a year covering savings, FD and RD interest. The new regime has neither.', cls=''),
    note('Money above your emergency fund (3–6 months of expenses) usually earns more in an FD: see the <a href="/bank-fd-calculator">bank FD calculator</a>.'),
])
BSB_FAQ = [
    ('How much interest will ₹1 lakh earn in a savings account in a year?',
     f'About {inr(sb_yr(100000, 2.5))} at an example 2.5%, {inr(sb_yr(100000, 3))} at 3% and {inr(sb_yr(100000, 4))} at 4%. Pick your bank above to load its rate.'),
    ('Up to what balance is savings interest tax-free?',
     f'Under the old regime, 80TTA covers ₹10,000 of interest a year: a steady balance of about {inr(cap_bal(10000, 2.5))} at 2.5% or {inr(cap_bal(10000, 3))} at 3%. The new regime has no such deduction.'),
    ('Is TDS deducted on savings account interest?',
     'No. Banks do not deduct TDS on savings interest, but it is taxable: add it to your income in your return.'),
]
HUB = {BFD_F: (BFD, BFD_FAQ), BRD_F: (BRD, BRD_FAQ), BSB_F: (BSB, BSB_FAQ)}

PAGES = {FD_F: fd_page, RD_F: rd_page, SB_F: sb_page, CI_F: ci_page, SI_F: si_page, INF_F: inf_page}


def main():
    for f, fn in PAGES.items():
        s0 = open(f, encoding='utf-8').read()
        s = set_js(strip(s0), f)
        s = fn(s, f)
        s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{MODIFIED}"', s, count=1)
        s = re.sub(r'<time pubdate="pubdate" datetime="[^"]*">Updated on : [^<]*</time>',
                   '<time pubdate="pubdate" datetime="2026-12-31">Updated on : Dec 31, 2026</time>', s, count=1)
        s = re.sub(r'<time datetime="[^"]*">Updated : [^<]*</time>', '<time datetime="2026-12-31T10:00:00+05:30">Updated : December 31, 2026</time>', s, count=1)
        n = check_dupes(f, s)
        if s != s0:
            open(f, 'w', encoding='utf-8').write(s)
        print(f, 'ok,', n, 'visible FAQs')
    for f, (block, qa) in HUB.items():
        s0 = open(f, encoding='utf-8').read()
        s = strip(s0)
        a = '                    <h2 id="faq">'
        assert a in s, (f, a)
        s = s.replace(a, block + a, 1)
        s = gen_faq(s, qa)
        s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{MODIFIED}"', s, count=1)
        s = re.sub(r'<time datetime="[\d-]+">Updated [^<]*</time>', '<time datetime="2026-12-31">Updated 31 December 2026</time>', s, count=1)
        n = check_dupes(f, s)
        if s != s0:
            open(f, 'w', encoding='utf-8').write(s)
        print(f, 'ok,', n, 'visible FAQs')
    subprocess.run([sys.executable, 'tools/sync-faq-schema.py', '--fix', *LEGACY], check=True, stdout=subprocess.DEVNULL)
    for w in WARN:
        print('WARNING:', w)


if __name__ == '__main__':
    main()
