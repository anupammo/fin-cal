from base import field, select, check

AGE = [('normal', 'Below 60 years'), ('senior', '60 to 79 years'), ('super', '80 years and above')]

form = (field('sal', 'Annual salary (gross)', 1500000, 300000, 5000000, 10000)
        + select('age', 'Your age', AGE, 'normal')
        + '''        <h3 class="h6 mt-4 mb-2">Section 80C investments this year (limit ₹1.5 lakh)</h3>
''' + field('epf', 'Your EPF / VPF contribution', 72000, 0, 300000, 1000, slider=False,
                help='Usually 12% of basic pay; see your salary slip.')
        + field('ppf', 'PPF deposit', 0, 0, 150000, 5000, slider=False)
        + field('elss', 'ELSS mutual funds', 0, 0, 150000, 5000, slider=False)
        + field('lic', 'Life insurance premium', 0, 0, 150000, 1000, slider=False)
        + field('homep', 'Home-loan principal repaid', 0, 0, 300000, 5000, slider=False)
        + field('fees', "Children's tuition fees (up to 2 children)", 0, 0, 300000, 5000, slider=False)
        + field('oth', 'NSC, tax-saver FD, SSY, SCSS and others', 0, 0, 300000, 5000, slider=False)
        + '''        <h3 class="h6 mt-4 mb-2">Beyond 80C</h3>
''' + field('nps', 'Own NPS contribution – 80CCD(1B), extra ₹50,000', 0, 0, 50000, 1000, slider=False)
        + field('hself', 'Health insurance for self, spouse, children – 80D', 0, 0, 50000, 1000, slider=False)
        + field('hpar', 'Health insurance for parents – 80D', 0, 0, 50000, 1000, slider=False)
        + check('parSen', 'My parents are 60 or older', False)
        + '''        <details class="mb-3">
            <summary class="fw-semibold mb-2">Other old-regime deductions (optional)</summary>
''' + field('hra', 'HRA exemption', 0, 0, 1000000, 5000, slider=False,
                help='Use the <a href="hra-calculator">HRA calculator</a> to work this out.')
        + field('hint', 'Home-loan interest – Sec 24(b), max ₹2 lakh', 0, 0, 200000, 5000, slider=False)
        + '''        </details>
''')

result = '''                                <h2 class="h5 mb-3">Your tax-saving position</h2>
                                <div class="ng-kpi mb-2"><small>Section 80C used</small><span class="ng-big" id="used">–</span></div>
                                <div class="ng-bar mb-1"><span id="bUsed" style="background:#138808"></span></div>
                                <p class="small text-muted mb-3" id="room"></p>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi" id="boxNew"><small>Tax – new regime</small><b id="newTax">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi" id="boxOld"><small>Tax – old regime</small><b id="oldTax">–</b></div></div>
                                </div>
                                <p id="verdict" class="mb-3"></p>
                                <p id="tip" class="mb-3"></p>
                                <table class="table ng-table">
                                    <thead><tr><th scope="col">Deduction (old regime)</th><th class="text-end" scope="col">Allowed</th></tr></thead>
                                    <tbody id="ded"></tbody>
                                </table>'''

script = r'''        function calc() {
            var f = NG.inr, age = document.getElementById('age').value;
            var raw80c = NG.val('epf') + NG.val('ppf') + NG.val('elss') + NG.val('lic') + NG.val('homep') + NG.val('fees') + NG.val('oth');
            var LIM = (NG.rules && NG.rules().limits) || { c80: 150000, ccd1b: 50000, d80Self: 25000, d80SelfSenior: 50000, d80Parents: 25000, d80ParentsSenior: 50000, homeLoan: 200000 };
            var C80 = LIM.c80, c80 = Math.min(raw80c, C80), room = C80 - c80;
            var nps = Math.min(NG.val('nps'), LIM.ccd1b);
            var selfCap = age === 'normal' ? LIM.d80Self : LIM.d80SelfSenior;
            var parCap = document.getElementById('parSen').checked ? LIM.d80ParentsSenior : LIM.d80Parents;
            var d80 = Math.min(NG.val('hself'), selfCap) + Math.min(NG.val('hpar'), parCap);
            var base = { gross: NG.val('sal'), salaried: true, ageGroup: age, ded80D: d80, nps1B: nps,
                         hra: NG.val('hra'), homeLoan: NG.val('hint') };
            var o = NG.computeTax('old', Object.assign({ ded80C: c80 }, base));
            var full = NG.computeTax('old', Object.assign({ ded80C: C80 }, base));
            var n = NG.computeTax('new', base);
            NG.setText('used', f(c80) + ' of ' + f(C80));
            document.getElementById('bUsed').style.width = (c80 / C80 * 100) + '%';
            NG.setText('room', room > 0 ? f(room) + ' of 80C room left' + (raw80c > C80 ? '' : '.') :
                (raw80c > C80 ? 'Limit reached: ' + f(raw80c - C80) + ' above the cap earns no extra deduction.' : 'Limit fully used.'));
            NG.setText('newTax', f(n.total)); NG.setText('oldTax', f(o.total));
            var best = n.total <= o.total ? 'new' : 'old';
            document.getElementById('boxNew').classList.toggle('ng-best', best === 'new');
            document.getElementById('boxOld').classList.toggle('ng-best', best === 'old');
            var diff = Math.abs(n.total - o.total);
            NG.setHTML('verdict', diff === 0 ? 'Both regimes give the same tax.' :
                '<b>The ' + best + ' regime is cheaper by ' + f(diff) + '</b> a year.' +
                (best === 'new' ? ' 80C, 80D and NPS 80CCD(1B) deductions do not count in the new regime, so invest for your goals, not just for tax.' : ''));
            var save = o.total - full.total;
            NG.setHTML('tip', room > 0 && save > 0 ?
                'Investing the remaining <b>' + f(room) + '</b> in 80C would cut your old-regime tax by <b>' + f(save) + '</b>' +
                (full.total < n.total ? ' — and make the old regime the better choice.' : (best === 'new' ? ', but the new regime would still be cheaper.' : '.')) :
                (room > 0 ? 'Extra 80C investment would not reduce your tax further.' : ''));
            function r(l, v) { return '<tr><td>' + l + '</td><td class="text-end">' + f(v) + '</td></tr>'; }
            NG.setHTML('ded', r('Standard deduction', o.stdDeduction) + r('Section 80C', c80) + r('NPS 80CCD(1B)', nps) +
                r('Section 80D', d80) + r('HRA + home-loan interest', NG.val('hra') + Math.min(NG.val('hint'), LIM.homeLoan)) +
                '<tr><td><b>Taxable income (old)</b></td><td class="text-end"><b>' + f(o.taxable) + '</b></td></tr>');
        }
        NG.bind(calc);'''

content = '''                    <h2>How to use this 80C planner</h2>
                    <p>Enter your salary and what you have already put into tax-saving investments this financial year.
                        The planner adds up your Section 80C investments against the <b>₹1.5 lakh limit</b>, adds the
                        extra deductions for NPS and health insurance, and shows your tax under <b>both the old and the
                        new regime</b> for FY 2026-27. It also tells you how much the rest of your 80C room would really
                        save — so you only invest for tax if it is worth it.</p>
                    <p><b>Deadline:</b> investments must be made by <b>31 March 2027</b> to count for FY 2026-27. Most
                        employers ask for proofs in January–February, so plan before then.</p>

                    <h2>Does 80C still matter?</h2>
                    <p>Only in the <b>old tax regime</b>. The new regime — the default since FY 2023-24 — does not allow
                        80C, 80D or 80CCD(1B). With zero tax up to ₹12 lakh of taxable income (₹12.75 lakh for salaried
                        people) and lower slab rates, the new regime is cheaper for most people unless their deductions
                        are large. Employer NPS contribution under 80CCD(2) is the one deduction allowed in both regimes.</p>

                    <h2>Section 80C options compared (December 2026)</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>Option</th><th>Return</th><th>Lock-in</th><th>Tax on returns</th></tr></thead>
                        <tbody>
                            <tr><td><a href="epf-calculator">EPF / VPF</a></td><td>8.25% (FY 2025-26)</td><td>Till retirement*</td><td>Tax-free (limits apply)</td></tr>
                            <tr><td><a href="ppf-calculator">PPF</a></td><td>7.1%</td><td>15 years</td><td>Tax-free</td></tr>
                            <tr><td><a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi (SSY)</a></td><td>8.2%</td><td>Till daughter is 21</td><td>Tax-free</td></tr>
                            <tr><td>ELSS mutual funds</td><td>Market-linked</td><td>3 years</td><td>LTCG tax above ₹1.25 lakh a year</td></tr>
                            <tr><td><a href="national-savings-certificate-nsc-calculator">NSC</a></td><td>7.7%</td><td>5 years</td><td>Taxable</td></tr>
                            <tr><td><a href="senior-citizens-savings-scheme-scss-calculator">SCSS</a> (60+)</td><td>8.2%</td><td>5 years</td><td>Taxable</td></tr>
                            <tr><td>Tax-saver bank FD</td><td>Bank rate</td><td>5 years</td><td>Taxable</td></tr>
                            <tr><td>Life insurance premium</td><td>—</td><td>Policy term</td><td>Payout usually tax-free</td></tr>
                            <tr><td>Home-loan principal, tuition fees</td><td>—</td><td>—</td><td>—</td></tr>
                        </tbody>
                    </table></div>
                    <p class="small">*Partial withdrawals allowed for specific needs. Small-savings rates are for
                        October–December 2026 and are reviewed every quarter.</p>

                    <h2>Beyond ₹1.5 lakh: other deductions</h2>
                    <!-- taxrules:other-deductions -->
                    <ul>
                        <li><b>NPS – 80CCD(1B):</b> an extra ₹50,000 for your own NPS contribution, over and above
                            80C.</li>
                        <li><b>Health insurance – 80D:</b> up to ₹25,000 for yourself, spouse and children (₹50,000 if
                            you are 60+), plus up to ₹25,000 for parents (₹50,000 if they are 60+). Preventive health
                            check-ups of up to ₹5,000 count within these limits.</li>
                        <li><b>Employer NPS – 80CCD(2):</b> allowed in both regimes.</li>
                        <li><b>HRA and home-loan interest (24(b)):</b> old regime only.</li>
                    </ul>
                    <!-- /taxrules:other-deductions -->

                    <h2>Example</h2>
                    <p>A salaried person earning ₹15 lakh with ₹72,000 of EPF and ₹25,000 of health insurance pays about
                        <b>₹97,500</b> in the new regime and about <b>₹2.27 lakh</b> in the old regime. Filling the
                        remaining ₹78,000 of 80C would save about ₹24,300 in the old regime — still far more than the new
                        regime. For this person, extra 80C investing only makes sense for its own sake (for example PPF as
                        safe long-term savings), not for tax.</p>

                    <h2>Related calculators</h2>
                    <p><a href="income-tax-calculator">Income tax calculator (old vs new)</a> · <a href="hra-calculator">HRA calculator</a> ·
                        <a href="ppf-calculator">PPF calculator</a> · <a href="national-pension-system-nps-calculator">NPS calculator</a> ·
                        <a href="salary-calculator">In-hand salary calculator</a></p>
'''

faqs = [
    ('What is the maximum deduction under Section 80C?',
     '₹1.5 lakh in a financial year, across all eligible investments and payments together — EPF, PPF, ELSS, life insurance, home-loan principal, tuition fees, NSC, tax-saver FDs, SSY and SCSS.'),
    ('Can I claim 80C in the new tax regime?',
     'No. Section 80C, 80D and 80CCD(1B) deductions are allowed only in the old tax regime. In the new regime only the standard deduction and employer NPS contribution under 80CCD(2) reduce taxable income.'),
    ('What is the last date for 80C investments for FY 2026-27?',
     '31 March 2027. Investments made after that count for the next financial year. Employers usually collect proofs in January and February.'),
    ('Is NPS part of the ₹1.5 lakh 80C limit?',
     'Your own NPS contribution can count under 80CCD(1) within the ₹1.5 lakh limit, and an extra ₹50,000 is available under 80CCD(1B) on top of it — both in the old regime only.'),
    ('Which is the best 80C investment?',
     'It depends on your goal. EPF/VPF and PPF are safe and tax-free; SSY suits parents of a daughter; ELSS has the shortest lock-in (3 years) and the highest growth potential, but with market risk.'),
]

PAGE = dict(
    alternates=['en', 'hi', 'bn'],
    slug='80c-tax-saving-calculator',
    title='80C Calculator FY 2026-27: Tax-Saving Planner | Nivesguru',
    description='Plan your 80C, 80D and NPS tax saving for FY 2026-27. See how much of the ₹1.5 lakh limit you have used, what more would save, and old vs new regime tax.',
    app_name='80C Tax-Saving Planner',
    h1='80C Tax-Saving Planner FY 2026-27',
    crumb='80C Tax-Saving Calculator',
    tagline='₹1.5 lakh 80C limit · NPS 80CCD(1B) · 80D · old vs new regime · deadline 31 March 2027',
    basis='Limits per the Income-tax Act (unchanged for FY 2026-27)',
    form=form, result=result, script=script, content=content, faqs=faqs,
)
