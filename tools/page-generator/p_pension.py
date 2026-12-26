from base import field, select

form = (field('sal', 'Average monthly basic + DA (last 60 months)', 15000, 5000, 200000, 500)
        + field('svc', 'Years of EPS service', 25, 1, 42, 1, prefix='', suffix='years')
        + field('mos', 'Extra months of service', 0, 0, 11, 1, prefix='', suffix='months')
        + select('age', 'Age when pension starts',
                 [('50', '50 (early)'), ('51', '51 (early)'), ('52', '52 (early)'), ('53', '53 (early)'),
                  ('54', '54 (early)'), ('55', '55 (early)'), ('56', '56 (early)'), ('57', '57 (early)'),
                  ('58', '58 (normal)'), ('59', '59 (deferred)'), ('60', '60 (deferred)')], '58')
        + select('cap', 'Which wage is used?',
                 [('yes', 'Standard: wage capped at ₹15,000'),
                  ('no', 'Higher pension option: actual wage')], 'yes'))

result = '''                                <h2 class="h5 mb-3">Your EPS pension</h2>
                                <div class="ng-kpi mb-3"><small>Monthly pension</small><span class="ng-big" id="pm">–</span></div>
                                <table class="table ng-table"><tbody id="det"></tbody></table>
                                <p class="small mb-0" id="note"></p>'''

script = r'''        function calc() {
            var sal = NG.val('sal'), y = Math.floor(NG.val('svc')), mo = Math.floor(NG.val('mos'));
            var age = parseInt(document.getElementById('age').value, 10);
            var capped = document.getElementById('cap').value === 'yes';
            var wage = capped ? Math.min(sal, 15000) : sal;
            var svc = y + (mo >= 6 ? 1 : 0);
            var bonus = svc >= 20 ? 2 : 0;
            var used = svc + bonus;
            var base = wage * used / 70;
            var adj = age < 58 ? -(58 - age) * 4 : (age > 58 ? (age - 58) * 4 : 0);
            var pm = base * (1 + adj / 100);
            var eligible = y + mo / 12 >= 10;
            if (eligible && pm < 1000) pm = 1000;
            NG.setText('pm', eligible ? NG.inr(Math.round(pm)) : 'Not eligible yet');
            NG.setHTML('det',
                '<tr><td>Pensionable wage</td><td class="text-end">' + NG.inr(wage) + '</td></tr>' +
                '<tr><td>Service counted</td><td class="text-end">' + svc + ' yrs' + (bonus ? ' + 2 bonus' : '') + ' = ' + used + ' yrs</td></tr>' +
                '<tr><td>Formula</td><td class="text-end">' + NG.inr(wage) + ' × ' + used + ' ÷ 70 = ' + NG.inr(Math.round(base)) + '</td></tr>' +
                '<tr><td>Age adjustment</td><td class="text-end">' + (adj === 0 ? 'None (age 58)' : (adj > 0 ? '+' : '') + adj + '%') + '</td></tr>' +
                '<tr><td>Yearly pension</td><td class="text-end">' + (eligible ? NG.inr(Math.round(pm) * 12) : '–') + '</td></tr>');
            var note = !eligible ? 'EPS pension needs at least 10 years of service. With less, you can take a withdrawal benefit (Table D) or carry the service forward with a scheme certificate.' :
                (pm === 1000 ? 'Raised to the ₹1,000 minimum pension.' :
                (capped && sal > 15000 ? 'Your wage is above ₹15,000, so the standard formula uses ₹15,000. Switch to the higher pension option only if you opted for it with your employer.' :
                'Pension is paid every month for life; after you, a family pension goes to your spouse and children.'));
            NG.setText('note', note);
        }
        NG.bind(calc);'''

content = '''                    <h2>EPS pension formula</h2>
                    <p>If you have worked in a job with PF (EPF), part of your employer's contribution goes to the
                        Employees' Pension Scheme (EPS 1995). After 10 years of service it pays you a monthly pension
                        for life. The formula is:</p>
                    <p class="ng-formula">Monthly pension = Pensionable salary × Pensionable service ÷ 70</p>
                    <ul>
                        <li><b>Pensionable salary</b> is the average basic + DA of your last 60 months, capped at
                            <b>₹15,000</b> unless you opted for the higher pension.</li>
                        <li><b>Pensionable service</b> is counted in whole years; six months or more rounds up to a
                            full year.</li>
                        <li><b>Bonus:</b> with 20 years of service or more, 2 extra years are added.</li>
                    </ul>

                    <h2>Example</h2>
                    <p>Suppose your basic + DA is ₹40,000 and you have 25 years of EPS service. The wage used is
                        ₹15,000 and the service counted is 25 + 2 = 27 years. Pension = 15,000 × 27 ÷ 70 =
                        <b>₹5,786 a month</b> at age 58.</p>

                    <h2>Pension by years of service (₹15,000 wage, age 58)</h2>
                    <table class="table ng-table">
                        <thead><tr><th>Service</th><th>Years counted</th><th class="text-end">Monthly pension</th></tr></thead>
                        <tbody>
                            <tr><td>10 years</td><td>10</td><td class="text-end">₹2,143</td></tr>
                            <tr><td>15 years</td><td>15</td><td class="text-end">₹3,214</td></tr>
                            <tr><td>20 years</td><td>22</td><td class="text-end">₹4,714</td></tr>
                            <tr><td>25 years</td><td>27</td><td class="text-end">₹5,786</td></tr>
                            <tr><td>30 years</td><td>32</td><td class="text-end">₹6,857</td></tr>
                            <tr><td>33 years</td><td>35</td><td class="text-end">₹7,500</td></tr>
                        </tbody>
                    </table>

                    <h2>Early and deferred pension</h2>
                    <ul>
                        <li><b>Normal pension</b> starts at 58.</li>
                        <li><b>Early pension</b> can start from 50, but it is cut by <b>4% for each year</b> before
                            58. At 50 that is 32% less, for life.</li>
                        <li><b>Deferred pension</b>: if you keep working and contributing after 58, you can start at
                            59 or 60 and get 4% more for each year of deferment.</li>
                    </ul>

                    <h2>Minimum pension and less than 10 years</h2>
                    <p>The minimum EPS pension is <b>₹1,000 a month</b>. If you leave with less than 10 years of
                        service, you do not get a monthly pension. You can withdraw a lump sum (Table D benefit), or
                        take a scheme certificate so the service adds up with your next job.</p>

                    <h2>Higher pension option</h2>
                    <p>After the Supreme Court judgment of November 2022, members who opted for EPS on their actual
                        salary (above ₹15,000) get a pension on that actual wage. Choose "Higher pension option" above
                        only if your employer and EPFO have approved it for you; otherwise the ₹15,000 cap applies.</p>

                    <h2>This is not the government pension</h2>
                    <p>Central and state government employees who joined before 2004 get a pension under the old
                        pension scheme; those who joined later are in NPS or UPS. This calculator is for private and
                        PSU employees with PF. For NPS, use the <a href="national-pension-system-nps-calculator">NPS
                        calculator</a>.</p>

                    <h2>Related calculators</h2>
                    <p><a href="epf-calculator">EPF calculator</a> · <a href="retirement-calculator">Retirement calculator</a> ·
                        <a href="national-pension-system-nps-calculator">NPS calculator</a> ·
                        <a href="apy-calculator">Atal Pension Yojana calculator</a> ·
                        <a href="gratuity-calculator">Gratuity calculator</a></p>
'''

faqs = [
    ('How is EPS pension calculated?',
     'Monthly pension = pensionable salary × pensionable service ÷ 70. Pensionable salary is the average basic + DA of the last 60 months, capped at ₹15,000 unless you have the higher pension. Two bonus years are added once you have 20 years of service.'),
    ('What is the maximum EPS pension?',
     'With the ₹15,000 wage cap and 35 years counted, the pension is ₹15,000 × 35 ÷ 70 = ₹7,500 a month. Members on the higher pension option can get more because their actual wage is used.'),
    ('What is the minimum EPS pension?',
     'The minimum EPS pension is ₹1,000 a month for members with at least 10 years of service.'),
    ('Can I get EPS pension at 50?',
     'Yes, early pension is available from age 50 with at least 10 years of service, but it is reduced by 4% for every year before 58, so 32% less at 50.'),
    ('What if I have less than 10 years of service?',
     'You do not get a monthly pension. You can withdraw the pension amount as a lump sum under Table D, or take a scheme certificate and add the service to your next job.'),
]

PAGE = dict(
    slug='pension-calculator',
    title='Pension Calculator 2026: EPS Pension Formula & Monthly Amount | Nivesguru',
    description='Free EPS pension calculator for PF members. Find your monthly pension with the ₹15,000 wage cap, 2-year bonus, early pension at 50 and the higher pension option.',
    app_name='EPS Pension Calculator',
    h1='Pension Calculator – How Much EPS Pension Will You Get?',
    crumb='Pension Calculator',
    tagline='EPS 1995 formula · ₹15,000 wage cap · 2-year bonus · early & deferred pension · higher pension',
    basis='Employees’ Pension Scheme, 1995 (EPFO)',
    form=form, result=result, script=script, content=content, faqs=faqs,
)
