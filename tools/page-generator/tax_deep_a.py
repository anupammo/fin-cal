"""Tax-season depth for the English HRA, EPF and gratuity calculators (worked tables, rules, FAQs).

These three pages are built by build.py from p_hra.py, p_epf.py and p_gratuity.py and then run through the link/theme
pipeline. This script edits the built HTML afterwards, so re-run it after rebuilding any of them.

Idempotent: every added block sits between <!-- taxa-deep:* --> markers and is replaced on re-run. On the first run
a block takes the place of an older section it supersedes (matched by its heading); later runs only touch the
markers. Small text fixes are plain replacements that do nothing once applied.

The EPF rate is read from the EPF page's own rate field ("8.25% declared for FY 2025-26."), never typed here.
The visible FAQ on these pages is <h3>question</h3><p>answer</p> under <h2 id="faq">; the FAQPage JSON-LD is rebuilt
from that visible list on every run, so the two always match.

    python3 tools/page-generator/tax_deep_a.py
    node scripts/migrate-page.mjs hra-calculator.html epf-calculator.html gratuity-calculator.html
"""
import html as H, json, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

MODIFIED = '2026-12-30T10:00:00+05:30'
UPDATED = ('2026-12-30', 'Updated 30 December 2026')


def inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


def short(n):
    """₹ in lakh/crore with 2 decimals: keeps table cells narrow on phones."""
    if n >= 1e7:
        return f'₹{n / 1e7:.2f} crore'
    if n >= 1e5:
        return f'₹{n / 1e5:.2f} lakh'
    return inr(n)


def table(head, rows, cls=''):
    th = ''.join(f'<th scope="col" class="text-end">{h}</th>' if i else f'<th scope="col">{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<th scope="row">{c}</th>' if i == 0 else f'<td class="text-end">{c}</td>' for i, c in enumerate(r)) + '</tr>\n' for r in rows)
    return (f'                    <div class="table-responsive"><table class="table table-sm ng-table align-middle{cls}">\n'
            f'                        <thead><tr>{th}</tr></thead>\n                        <tbody>\n{tr}                        </tbody></table></div>\n')


def ul(items):
    return '                    <ul>\n' + ''.join(f'                        <li>{i}</li>\n' for i in items) + '                    </ul>\n'


def faq_html(qa):
    return ''.join(f'                    <h3>{q}</h3>\n                    <p>{a}</p>\n' for q, a in qa)


def links(pairs):
    return ' · '.join(f'<a href="{h}">{t}</a>' for h, t in pairs)


# ---------------------------------------------------------------- page helpers
def wrap(tag, body):
    return f'<!-- taxa-deep:{tag} -->\n{body}<!-- /taxa-deep:{tag} -->\n'


def put(s, tag, body, old=None, before=None):
    """Replace marker block `tag`; on the first run replace the `old` regex match, else insert before `before`."""
    mk = re.compile(rf'<!-- taxa-deep:{tag} -->\n.*?<!-- /taxa-deep:{tag} -->\n', re.S)
    blk = wrap(tag, body)
    if mk.search(s):
        return mk.sub(lambda m: blk, s, count=1)
    if old:
        m = re.search(old, s, re.S)
        if m:
            return s[:m.start()] + blk + s[m.end():]
    assert before and before in s, (tag, before)
    return s.replace(before, blk + before, 1)


def fix(s, old, new):
    return s.replace(old, new)


FAQ_END = '                    <p class="small text-muted mt-5">Disclaimer:'


def faq_region(s):
    i = s.index('<h2 id="faq">')
    return i, s.index('</section>', i)


def dedupe_faq(s):
    """Drop exact repeats of a visible question (keeps the first)."""
    i, j = faq_region(s)
    seg, seen, out, pos = s[i:j], set(), [], 0
    for m in re.finditer(r'[ \t]*<h3>(.*?)</h3>\n[ \t]*<p>.*?</p>\n', seg, re.S):
        q = clean(m.group(1))
        if q in seen:
            out.append(seg[pos:m.start()]); pos = m.end()
        seen.add(q)
    out.append(seg[pos:])
    return s[:i] + ''.join(out) + s[j:]


def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', H.unescape(t)).replace(' ,', ',').replace(' .', '.').strip()


def sync_faq_ld(s):
    i, j = faq_region(s)
    seg = re.sub(r'<!--.*?-->', '', s[i:j], flags=re.S)
    pairs = [(clean(q), clean(a)) for q, a in re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>', seg, re.S)]
    for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S):
        try:
            d = json.loads(m.group(2))
        except ValueError:
            continue
        if isinstance(d, dict) and d.get('@type') == 'FAQPage':
            d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]
            return s[:m.start(2)] + '\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n    ' + s[m.end(2):], len(pairs)
    raise SystemExit('no FAQPage block')


def dates(s):
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{MODIFIED}"', s, count=1)
    s = re.sub(r'(<meta property="article:modified_time" content=")[^"]*', rf'\g<1>{MODIFIED}', s, count=1)
    s = re.sub(r'<time datetime="[\d-]+">Updated [^<]*</time>', f'<time datetime="{UPDATED[0]}">{UPDATED[1]}</time>', s, count=1)
    return s


def finish(f, s, faq, before_faq=FAQ_END):
    s = put(s, 'faq', faq_html(faq), before=before_faq)
    s = dedupe_faq(s)
    s, n = sync_faq_ld(s)
    s = dates(s)
    open(f, 'w', encoding='utf-8').write(s)
    print(f, 'ok,', n, 'FAQs')


# ================================================================ HRA
def hra():
    f = 'hra-calculator.html'
    s = open(f, encoding='utf-8').read()
    # (label, monthly basic+DA, HRA, rent, city, metro %)
    EX = [('Kolkata', 30000, 10000, 15000, 50), ('Mumbai', 50000, 20000, 20000, 50), ('Lucknow', 100000, 50000, 55000, 40)]

    def calc(b, h, r, p):
        b, h, r = b * 12, h * 12, r * 12
        a, bb, c = h, max(0, r - b * 0.10), b * p / 100
        return a, bb, c, min(a, bb, c), h - min(a, bb, c)
    res = [calc(b, h, r, p) for _, b, h, r, p in EX]
    lo = lambda k: [('(a)', '(b)', '(c)')[[x[0], x[1], x[2]].index(x[3])] for x in res][k]
    rows = [
        ['Basic + DA a month'] + [inr(b) for _, b, _, _, _ in EX],
        ['HRA received a month'] + [inr(h) for _, _, h, _, _ in EX],
        ['Rent paid a month'] + [inr(r) for _, _, _, r, _ in EX],
        ['(a) HRA received in the year'] + [inr(x[0]) for x in res],
        ['(b) Rent − 10% of basic + DA'] + [inr(x[1]) for x in res],
        ['(c) ' + '/'.join(sorted({f'{p}%' for *_, p in EX}, reverse=True)) + ' of basic + DA'] + [inr(x[2]) for x in res],
        ['<b>Exempt HRA</b> (least)'] + [f'<b>{inr(x[3])}</b><br><span class="small text-muted">{lo(k)}</span>' for k, x in enumerate(res)],
        ['Taxable HRA'] + [inr(x[4]) for x in res],
    ]
    head = ['Example'] + [f'{c}<br><span class="small">{p}%</span>' for c, *_, p in EX]
    blr = calc(80000, 40000, 45000, 50), calc(80000, 40000, 45000, 40)
    TABLE = ('                    <h2>HRA exemption: three worked examples</h2>\n'
             '                    <p>The exempt amount is the <b>least</b> of (a) the HRA you actually receive, (b) rent paid minus 10% of '
             'basic + DA, and (c) 50% of basic + DA if you live in Delhi, Mumbai, Kolkata or Chennai (40% elsewhere). All three are worked out '
             'for the whole year. Each example below is limited by a different rule.</p>\n'
             + table(head, rows) +
             '                    <p class="small text-muted">Kolkata and Mumbai use 50%, Lucknow 40%. In the first example all the HRA is exempt '
             'because (a) is the lowest; in the second the rent limit (b) decides; in the third the 40% cap (c) decides. '
             'Basic + DA means basic pay plus dearness allowance where it counts for retirement benefits; it does not include other allowances.</p>\n'
             f'                    <p><b>Bengaluru, Hyderabad, Pune or Ahmedabad:</b> basic + DA ₹80,000, HRA ₹40,000 and rent ₹45,000 a month gives '
             f'(a) {inr(blr[0][0])}, (b) {inr(blr[0][1])} and (c) {inr(blr[0][2])} at 50% for FY 2026-27, so <b>{inr(blr[0][3])}</b> is exempt. '
             f'For FY 2025-26, when these cities used 40%, (c) was {inr(blr[1][2])} and only {inr(blr[1][3])} was exempt.</p>\n')
    RULES = ('                    <h2>HRA rules to check before you submit proofs</h2>\n'
             '                    <p>Employers usually collect rent proofs between January and March. If you miss the deadline, the employer deducts '
             'tax without the exemption, but you can still claim it in your income tax return under the old regime.</p>\n'
             + ul([
                 '<b>Old regime only.</b> There is no HRA exemption in the new tax regime, which is the default. If you plan to claim HRA, tell your '
                 'employer you are choosing the old regime. <a href="/old-vs-new-tax-regime-calculator">Check which regime leaves you with more</a>.',
                 '<b>Rent receipts.</b> Keep a receipt for each month (or quarter) with the landlord\'s name and address, the rent, the period and the '
                 'landlord\'s signature, plus the rent agreement. Paying by bank transfer or UPI gives you a clear record. '
                 '<a href="/rent-receipt-generator">Make rent receipts here</a>.',
                 '<b>Landlord\'s PAN above ₹1 lakh.</b> If the rent for the year is more than ₹1 lakh, give your employer the landlord\'s PAN. '
                 'If the landlord has no PAN, a signed declaration from them is usually asked for.',
                 '<b>Rent to parents is allowed</b> if the arrangement is genuine: you actually pay the rent (preferably by bank transfer), there is a '
                 'rent agreement, the parent owns the house, and the parent shows the rent as income in their own return. Rent paid to a spouse is '
                 'generally not accepted.',
                 '<b>No HRA for your own house.</b> If you live in a house you own, there is nothing to exempt.',
                 '<b>No HRA in your salary? Look at Section 80GG</b> (its number under the old Income-tax Act; the 2025 Act renumbers sections). Under the old regime, if your salary has no HRA at all, you can deduct rent paid. '
                 'The deduction is the least of ₹5,000 a month, 25% of your total income, or rent paid minus 10% of your total income ("total income" '
                 'here is worked out before this deduction). It is not available if you, your spouse or minor child own a house where you live or work, '
                 'and you file a short declaration with your return.',
             ]))
    s = put(s, 'table', TABLE, old=r'                    <h2>Example</h2>\n.*?</p>\n\n')
    s = put(s, 'rules', RULES + '\n', old=r'                    <h2>Documents and rules to remember</h2>\n.*?</ul>\n\n')
    # stale: the FY 2025-26 return (due July 2026) has been filed; this season's proofs are for FY 2026-27
    s = fix(s, '''If you live in one of the four new cities, choose FY 2025-26 in the calculator when filing the
                        return due in July 2026 (still 40%), and FY 2026-27 for this year's tax planning (50%).''',
            '''If you live in one of the four new cities, use FY 2026-27 (50%) for the proofs you give your
                        employer in January–March 2027. Choose FY 2025-26 (still 40%) only to check or revise last year's figures.''')
    s = fix(s, '<option value="2526">FY 2025-26 (ITR due July 2026)</option>', '<option value="2526">FY 2025-26 (last year)</option>')
    s = fix(s, 'FY 2025-26 option for ITR</p>', 'FY 2025-26 option for last year</p>')
    pay = calc(50000, 20000, 20000, 50)
    FAQ = [
        ('How much HRA is exempt on a ₹50,000 basic salary?',
         f'It depends on your HRA, rent and city. With basic + DA of ₹50,000, HRA of ₹20,000 and rent of ₹20,000 a month in Mumbai, the exempt '
         f'amount is {inr(pay[3])} a year (rent minus 10% of basic is the lowest of the three limits) and {inr(pay[4])} of HRA is taxable. '
         'Enter your own figures in the calculator above.'),
        ('What if my salary has no HRA but I pay rent?',
         'Under the old regime you may claim Section 80GG: the least of ₹5,000 a month, 25% of total income, or rent paid minus 10% of total income. '
         'You cannot claim it if you or your family own a house in the city where you live or work.'),
        ('Do I need rent receipts to claim HRA?',
         'Yes. Employers ask for rent receipts and usually the rent agreement before they allow the exemption. If yearly rent is above ₹1 lakh, '
         'they also need the landlord\'s PAN. Keep the receipts even after you file, in case the tax department asks.'),
        ('I missed giving rent proofs to my employer. Can I still claim HRA?',
         'Yes, under the old regime you can claim the exemption in your income tax return. Your employer will have deducted more tax, which comes '
         'back as a refund once the return is processed. Keep the receipts and agreement ready.'),
    ]
    finish(f, s, FAQ)
    return res


# ================================================================ EPF
def epf_sim(basic, years, rate, inc=0.0):
    """Same steps as the calculator on epf-calculator.html (EPS on, no opening balance)."""
    bal = tee = 0.0
    for _ in range(years):
        interest = 0.0
        for _m in range(12):
            ee = basic * 0.12
            pension = min(basic, 15000) * 0.0833
            er = basic * 0.12 - pension
            bal += ee + er
            interest += bal * rate / 12
            tee += ee
        bal += interest
        basic *= 1 + inc
    return bal, tee


def epf():
    f = 'epf-calculator.html'
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<div class="form-text">([\d.]+)% declared for (FY \d{4}-\d{2})\.</div>', s)
    R, FY = float(m.group(1)), m.group(2)
    assert float(re.search(r'id="rate" data-sync="rateR"\s+min="0" step="any" value="([\d.]+)"', s).group(1)) == R
    r = R / 100
    SAL, YRS = (15000, 25000, 50000, 100000), (10, 20, 30)
    rows = [[inr(b)] + [short(epf_sim(b, y, r)[0]) for y in YRS] for b in SAL]
    c25, own25 = epf_sim(25000, 20, r)
    TABLE = (f'                    <h2>EPF corpus table at {R:g}%</h2>\n'
             f'                    <p>What your EPF account could hold if your basic + DA stays the same and the rate stays at {R:g}% (declared for {FY}). '
             'You start from a zero balance.</p>\n'
             + table(['Basic + DA a month', 'After 10 years', 'After 20 years', 'After 30 years'], rows) +
             '                    <p class="small text-muted">Assumptions: you put in 12% of basic + DA; of your employer\'s 12%, 8.33% of basic up to ₹15,000 '
             '(about ₹1,250 a month) goes to the EPS pension and the rest, 3.67% at a ₹15,000 basic, goes to EPF (on a higher basic the employer is '
             'assumed to contribute 12% of the full basic). No salary increase. Interest is worked out monthly on the running balance and added once a year, '
             'as EPFO does. The EPS pension money is not included. With pay rises the corpus is larger: set "Expected yearly salary increase" in the '
             'calculator above.</p>\n\n')
    RULES = ('                    <h2>EPF rules worth knowing</h2>\n'
             + ul([
                 '<b>Contributions:</b> you contribute 12% of basic + DA. Your employer also contributes 12%, split between your EPF account and the '
                 'Employees\' Pension Scheme (EPS): 8.33% of basic up to ₹15,000 (at most ₹1,250 a month) goes to EPS and the rest to EPF.',
                 f'<b>Interest:</b> EPFO declares the rate each year ({R:g}% for {FY}). Interest is tax-free within the limit: interest on your own '
                 'contributions above ₹2.5 lakh a year (₹5 lakh if your employer does not contribute) is taxable. Employer contributions to EPF, NPS '
                 'and superannuation above ₹7.5 lakh a year are taxed too.',
                 '<b>Section 80C:</b> your own contribution counts towards the ₹1.5 lakh deduction under the old regime only.',
                 '<b>Withdrawal after 5 years is tax-free.</b> The 5 years of continuous service include earlier jobs if you transferred those balances. '
                 'A withdrawal before 5 years is taxable and may have TDS, except in cases such as ill health or the employer closing down.',
                 '<b>Partial withdrawals:</b> EPFO allows advances for buying or building a house, medical treatment, your own or your children\'s '
                 'education, and marriage. Each has its own minimum service and limit, and EPFO revised these rules in 2025, so check the current '
                 'conditions on the EPFO member portal before applying.',
                 '<b>Changing jobs:</b> your UAN (Universal Account Number) stays the same for life. Give it to your new employer so contributions '
                 'go to the same UAN, then move the old balance to the new account. Often this now happens automatically; if not, request the transfer '
                 'online on the official EPFO member portal or the UMANG app. Never share your EPFO password or OTP with anyone.',
             ]) + '\n')
    s = put(s, 'table', TABLE, before='                    <h2>Tax rules for EPF</h2>')
    s = put(s, 'rules', RULES, old=r'                    <h2>Tax rules for EPF</h2>\n.*?</ul>\n\n')
    FAQ = [
        ('How much EPF will I have after 20 years on a ₹25,000 basic?',
         f'About {short(c25)} at {R:g}%, if your basic stays at ₹25,000 and you start from zero. Of that, {inr(own25)} is your own contribution; '
         'the rest is the employer\'s EPF share and interest. Pay rises make it larger.'),
        ('Is EPF interest taxable?',
         'Mostly no. Interest is taxable only on the part of your own contributions above ₹2.5 lakh a year (₹5 lakh if your employer does not '
         'contribute). For most salaried people the full interest is tax-free.'),
        ('Can I withdraw EPF to buy a house or for medical treatment?',
         'Yes, as a partial withdrawal (advance). EPFO allows it for a house, medical treatment, education and marriage, each with its own '
         'service and amount conditions. Apply on the official EPFO member portal or the UMANG app.'),
        ('What happens to my EPF when I change jobs?',
         'Nothing is lost. Your UAN stays the same; give it to the new employer and transfer the old balance to the new account. Your service '
         'with both employers then counts together for the 5-year tax-free rule.'),
    ]
    finish(f, s, FAQ)
    return R, FY


# ================================================================ Gratuity
def gratuity():
    f = 'gratuity-calculator.html'
    s = open(f, encoding='utf-8').read()
    CAP = 2000000
    SAL, YRS = (30000, 50000, 100000, 200000), (5, 10, 20, 30)
    g = lambda sal, y: sal * 15 * y / 26
    cell = lambda v: f'{min(v, CAP) / 1e5:.2f}' + ('*' if v > CAP else '')
    over = [(sal, y) for sal in SAL for y in YRS if g(sal, y) > CAP]
    rows = [[f'{y} years'] + [cell(g(sal, y)) for sal in SAL] for y in YRS]
    head = ['Service'] + ['₹' + (f'{sal // 1000}k' if sal < 100000 else f'{sal // 100000} lakh') for sal in SAL]
    TABLE = ('                    <h2>How the formula works</h2>\n'
             '                    <p>For an employer covered by the Payment of Gratuity Act (now part of the Code on Social Security), gratuity is '
             '<b>last drawn basic + DA × 15 ÷ 26 × completed years of service</b>. You get 15 days\' wages for each year, and a month\'s wages are '
             'taken as 26 working days, so 15/26 of a month\'s salary for every year.</p>\n'
             '                    <p><b>Rounding:</b> part of a year that is <b>more than six months</b> counts as a full year. 10 years 7 months counts as '
             '11 years; 10 years 6 months counts as 10. For example, basic + DA of ₹50,000 and 10 years 7 months gives '
             f'₹50,000 × 15 ÷ 26 × 11 = <b>{inr(g(50000, 11))}</b>.</p>\n'
             '                    <h2>Gratuity table by salary and years of service</h2>\n'
             '                    <p>Gratuity in <b>₹ lakh</b> for a covered employer, by last drawn monthly basic + DA:</p>\n'
             + table(head, rows) +
             '                    <p class="small text-muted">* The formula gives '
             + ', '.join(f'{inr(g(sal, y))} ({inr(sal)}, {y} years)' for sal, y in over) +
             '; the Act caps gratuity at ₹20 lakh, which is also the tax-free limit for non-government employees. An employer may pay more, but the '
             f'extra is taxed. Example: 2.88 means {inr(g(50000, 10))}.</p>\n'
             f'                    <p><b>Employer not covered by the Act?</b> The usual formula is half a month\'s salary for each completed year: '
             f'salary × 15 ÷ 30 × years, generally on the average salary of the last 10 months. ₹50,000 for 10 years gives {inr(50000 * 15 * 10 / 30)}, '
             f'against {inr(g(50000, 10))} under the Act.</p>\n\n')
    RULES = ('                    <h2>Tax on gratuity and other rules</h2>\n'
             + ul([
                 '<b>Five years of service, usually.</b> Permanent employees normally need 5 years of continuous service. On death or disablement '
                 'there is no minimum, and the gratuity goes to the nominee or legal heirs in case of death.',
                 '<b>Government employees:</b> gratuity is fully tax-free.',
                 '<b>Other employees:</b> tax-free up to <b>₹20 lakh</b> over your whole working life, across all employers. Anything above is '
                 'taxed as salary at your slab rate.',
                 '<b>Employers not covered by the Act</b> often still pay gratuity; it is worked out at 15/30 (half a month\'s salary per completed '
                 'year), and the same ₹20 lakh tax-free limit applies.',
                 '<b>When it is paid:</b> the employer should pay within 30 days of it becoming due, usually your last working day.',
             ]) + '\n')
    s = put(s, 'table', TABLE, old=r'                    <h2>Example</h2>\n.*?</p>\n\n')
    s = put(s, 'rules', RULES, old=r'                    <h2>Tax on gratuity</h2>\n.*?</ul>\n\n')
    # calculator bug: the Act rounds up only a part-year of MORE than six months (6 months exactly does not count)
    s = fix(s, 'var years = cov ? y + (mo >= 6 ? 1 : 0) : y;', 'var years = cov ? y + (mo > 6 ? 1 : 0) : y;')
    FAQ = [
        ('How much gratuity will I get for 10 years on a ₹50,000 basic?',
         f'{inr(g(50000, 10))} if your employer is covered by the Act: ₹50,000 × 15 ÷ 26 × 10. If the employer is not covered, the 15/30 '
         f'formula gives {inr(50000 * 15 * 10 / 30)}. Up to ₹20 lakh is tax-free for non-government employees.'),
        ('Does 6 months of extra service count as a full year for gratuity?',
         'Only if it is more than six months. 9 years 7 months counts as 10 years, but 9 years 6 months counts as 9 years.'),
        ('How is gratuity calculated if my employer is not covered by the Gratuity Act?',
         'Usually as half a month\'s salary for each completed year (salary × 15 ÷ 30 × years), based on the average salary of the last '
         '10 months. Part-years are not rounded up. The ₹20 lakh tax-free limit still applies.'),
    ]
    finish(f, s, FAQ)
    return [(sal, [round(g(sal, y)) for y in YRS]) for sal in SAL]


if __name__ == '__main__':
    hra(); print('EPF rate', epf()); gratuity()
