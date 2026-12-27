"""Deeper SCSS page: payout table, "how much to deposit" tool, SCSS vs MIS vs bank FD vs Post Office TD, couple example, FAQs.

Rates are read from the site's own rate-check lines (SCSS, MIS and Post Office TD pages), so the numbers here move
with them. Idempotent: re-running replaces the blocks between the <!-- scss-deep:* --> markers.
After running, rebuild the FAQ markup:
    python3 tools/sync-faq-schema.py --fix senior-citizens-savings-scheme-scss-calculator.html
"""
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
F = 'senior-citizens-savings-scheme-scss-calculator.html'


def rate(page, pat):
    s = open(page, encoding='utf-8').read()
    return float(re.search(pat, s).group(1))


R = rate(F, r'Current rate: <b>([\d.]+)%')
MIS = rate('post-office-monthly-income-scheme-calculator.html', r'Current rate: <b>([\d.]+)%')
TD5 = rate('post-office-time-deposit-td-calculator.html', r'([\d.]+)% \(5 years\)')
Q = re.search(r'Current rate: <b>[^<]*</b> for ([A-Z][a-z]+–[A-Z][a-z]+ \d{4})', open(F, encoding='utf-8').read()).group(1)
LIMIT = 3000000


def inr(n):
    n = int(round(n)); s = str(n)
    if len(s) <= 3:
        return '₹' + s
    head, tail = s[:-3], s[-3:]
    head = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', head)
    return '₹' + head + ',' + tail


def lakh(n):
    return f'₹{n / 100000:g} lakh'


qt = lambda p: p * R / 400          # quarterly payout
yr = lambda p: p * R / 100          # yearly interest
need = lambda m: -(-m * 1200 / R // 1000) * 1000   # deposit for ₹m a month, rounded up to ₹1,000

rows = ''.join(
    f'<tr><th scope="row" class="text-nowrap">{lakh(p)}</th><td>{inr(qt(p))}</td><td>{inr(yr(p) / 12)}</td><td>{inr(yr(p))}</td>'
    f'<td class="d-none d-md-table-cell">{inr(yr(p) * 5)}</td><td class="d-none d-md-table-cell">{inr(p + yr(p) * 5)}</td></tr>'
    for p in (100000, 200000, 500000, 1000000, 1500000, 2000000, 2500000, 3000000))


def goal_note(d):
    if d <= LIMIT:
        return ''
    if d <= 2 * LIMIT:
        return ' — above ₹30 lakh, so split it with an account for your spouse'
    return ' — more than two ₹30 lakh accounts; add MIS or an FD'


goal_rows = ''.join(f'<li><b>{inr(m)} a month</b>: deposit about {inr(need(m))}{goal_note(need(m))}</li>'
                    for m in (5000, 10000, 15000, 20000, 30000))
couple_q = qt(LIMIT) * 2

A = f'''<!-- scss-deep:a -->
    <section class="my-5" id="scss-payout">
        <div class="container">
            <div class="row">
                <div class="col-lg-7 col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-4 px-md-5">
                            <h2 class="h3 my-3">SCSS interest table ({R:g}%, {Q})</h2>
                            <p class="lead fs-6">What each deposit pays you. SCSS pays interest every quarter, on 1 April, 1 July, 1 October and 1 January. You get the full deposit back after 5 years.</p>
                            <div class="table-responsive">
                                <table class="table table-sm lead fs-6 align-middle">
                                    <thead><tr><th scope="col">Deposit</th><th scope="col">Every quarter</th><th scope="col">Per month (average)</th><th scope="col">Per year</th><th scope="col" class="d-none d-md-table-cell">Interest in 5 years</th><th scope="col" class="d-none d-md-table-cell">Total received</th></tr></thead>
                                    <tbody>{rows}</tbody>
                                </table>
                            </div>
                            <p class="small text-muted mb-0">Quarterly interest = deposit × {R:g}% ÷ 4, rounded to the rupee. "Per month" is the quarterly payout divided by 3; the money actually arrives once a quarter. Limits: ₹1,000 minimum, ₹30 lakh maximum per person.</p>
                        </div>
                    </div>
                </div>
                <div class="col-lg-5 col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-4 px-md-5">
                            <h2 class="h3 my-3">How much to deposit for the income you need</h2>
                            <label for="scssGoal" class="form-label">Monthly income you want (₹)</label>
                            <input type="number" id="scssGoal" class="form-control fs-5" min="100" max="100000" step="100" value="10000" inputmode="numeric">
                            <p class="lead fs-6 mt-3 mb-1" id="scssGoalOut" aria-live="polite"></p>
                            <p class="small text-muted" id="scssGoalNote"></p>
                            <ul class="lead fs-6 ps-3 mb-0">{goal_rows}</ul>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
    <script>
    (function(){{var R={R},L={LIMIT},i=document.getElementById('scssGoal'),o=document.getElementById('scssGoalOut'),n=document.getElementById('scssGoalNote'),t;
    function f(x){{return '₹'+Math.round(x).toLocaleString('en-IN')}}
    function u(){{var m=+i.value||0,d=Math.ceil(m*1200/R/1000)*1000,q=d*R/400;
    o.innerHTML='Deposit needed: <b>'+f(d)+'</b><br>You get '+f(q)+' every quarter (about '+f(q/3)+' a month).';
    n.textContent=d<=L?'Fits in one account (limit ₹30 lakh per person). Interest is paid quarterly, so keep some cash aside for the months in between.':d<=2*L?'Above the ₹30 lakh limit for one person. Open a second account in your spouse\\'s name (they also need to be eligible) and split the deposit.':'Above two full accounts (₹60 lakh for a couple). Put the rest in Post Office MIS or a bank FD.';
    clearTimeout(t);t=setTimeout(function(){{if(window.gtag)gtag('event','scss_goal_calc',{{monthly:m}})}},1500)}}
    i.addEventListener('input',u);u()}})();
    </script>
<!-- /scss-deep:a -->
'''

B = f'''<!-- scss-deep:b -->
    <section class="my-5" id="scss-vs-mis-fd">
        <div class="container">
            <div class="row">
                <div class="col-12">
                    <h2 class="h3 my-4">SCSS vs Post Office MIS vs bank FD vs Post Office TD</h2>
                    <p class="lead fs-6">Four common choices for a retiree who wants safe, regular income. They differ in who can open them, how often they pay and how they are taxed.</p>
                    <div class="table-responsive">
                        <table class="table table-sm lead fs-6 align-middle">
                            <thead><tr><th scope="col"></th><th scope="col">SCSS</th><th scope="col">Post Office MIS</th><th scope="col">Bank FD (senior citizen)</th><th scope="col">Post Office TD (5 years)</th></tr></thead>
                            <tbody>
                                <tr><th scope="row">Interest ({Q})</th><td>{R:g}%</td><td>{MIS:g}%</td><td>Varies by bank — <a href="/bank-fd-calculator">compare banks</a></td><td>{TD5:g}%</td></tr>
                                <tr><th scope="row">Paid out</th><td>Every quarter</td><td>Every month</td><td>Monthly, quarterly or at maturity</td><td>Every year</td></tr>
                                <tr><th scope="row">Who can open</th><td>60 and above; retirees from 55; defence retirees from 50</td><td>Any resident adult</td><td>Anyone; seniors usually get a higher rate</td><td>Any resident</td></tr>
                                <tr><th scope="row">Limit</th><td>₹30 lakh per person</td><td>₹9 lakh single, ₹15 lakh joint</td><td>No upper limit</td><td>No upper limit</td></tr>
                                <tr><th scope="row">Term</th><td>5 years, extendable in 3-year blocks</td><td>5 years</td><td>Your choice, 7 days to 10 years</td><td>5 years</td></tr>
                                <tr><th scope="row">Section 80C</th><td>Yes, up to ₹1.5 lakh (old regime)</td><td>No</td><td>Only the 5-year tax-saver FD</td><td>Yes (old regime)</td></tr>
                                <tr><th scope="row">Interest taxed</th><td colspan="4">Yes, at your slab rate in all four. TDS on SCSS and bank FDs applies if a senior's interest exceeds ₹1 lakh a year; Form 15H can stop it if no tax is due on your total income.</td></tr>
                                <tr><th scope="row">Safety</th><td>Government-backed</td><td>Government-backed</td><td>Insured up to ₹5 lakh per bank (DICGC)</td><td>Government-backed</td></tr>
                            </tbody>
                        </table>
                    </div>
                    <h3 class="h4 mt-4">Which one to pick</h3>
                    <ul class="lead fs-6">
                        <li><b>You are 60 or older and want the highest safe income:</b> start with SCSS. It currently pays {R:g}%, the rate is fixed for the full 5 years, and the deposit counts for 80C under the old regime.</li>
                        <li><b>You need money every month:</b> SCSS pays only quarterly. Add <a href="/post-office-monthly-income-scheme-calculator">Post Office MIS</a> ({MIS:g}%, paid monthly) or a bank FD with monthly payout to fill the gap.</li>
                        <li><b>You have more than ₹30 lakh:</b> open a second SCSS for your spouse if they are eligible, then use MIS, a <a href="/post-office-time-deposit-td-calculator">Post Office TD</a> or FDs for the rest.</li>
                        <li><b>You may need the money early or want a short term:</b> a <a href="/bank-fd-calculator">bank FD</a> is more flexible. Keep each bank under the ₹5 lakh DICGC cover.</li>
                    </ul>
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-4 px-md-5">
                            <h3 class="h4 my-2">Example: a retired couple with ₹60 lakh</h3>
                            <p class="lead fs-6">Both are over 60. Each opens an SCSS account in their own name with ₹30 lakh, the most one person can hold.</p>
                            <ul class="lead fs-6 mb-2">
                                <li>Each account pays <b>{inr(qt(LIMIT))} every quarter</b> ({inr(yr(LIMIT))} a year).</li>
                                <li>Together: <b>{inr(couple_q)} every quarter</b>, which works out to about <b>{inr(couple_q / 3)} a month</b>.</li>
                                <li>Over 5 years the couple earns {inr(yr(LIMIT) * 10)} in interest and gets the full ₹60 lakh back.</li>
                            </ul>
                            <p class="small text-muted mb-0">At the {Q} rate of {R:g}%; your rate is fixed on the day you open the account. Each spouse is taxed on their own interest, and each can claim up to ₹1.5 lakh under 80C in the old regime. Each account earns {inr(yr(LIMIT))} a year, so TDS applies unless Form 15H is accepted. Check other amounts with the calculator above or the <a href="/income-tax-calculator">income tax calculator</a>.</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
<!-- /scss-deep:b -->
'''

FAQ = f'''<!-- scss-deep:faq -->

                    <p><strong>Q : </strong>How much interest will I get on ₹10 lakh in SCSS?</p>
                    <p class="lead fs-6">At {R:g}%, ₹10 lakh pays {inr(qt(1000000))} every quarter, which is {inr(yr(1000000))} a year or about {inr(yr(1000000) / 12)} a month. Over 5 years that is {inr(yr(1000000) * 5)} in interest, and you get the ₹10 lakh back at maturity.</p>

                    <p><strong>Q : </strong>How much should I deposit in SCSS to get ₹20,000 a month?</p>
                    <p class="lead fs-6">About {inr(need(20000))} at {R:g}%, which pays {inr(qt(need(20000)))} a quarter. That fits under the ₹30 lakh limit for one person. The most one account can pay is {inr(qt(LIMIT))} a quarter (about {inr(yr(LIMIT) / 12)} a month).</p>

                    <p><strong>Q : </strong>Can I open an SCSS account before 60?</p>
                    <p class="lead fs-6">Yes, in two cases. If you retired between 55 and 60, you can invest within one month of receiving your retirement benefits. Retired defence personnel can open one from age 50, on the same condition.</p>

                    <p><strong>Q : </strong>What happens if I close my SCSS account early?</p>
                    <p class="lead fs-6">Before 1 year, any interest already paid is taken back from your deposit. Between 1 and 2 years, 1.5% of the deposit is deducted. After 2 years, 1% of the deposit is deducted.</p>
<!-- /scss-deep:faq -->
'''

s = open(F, encoding='utf-8').read()


def strip(s, tag):
    return re.sub(rf'<!-- scss-deep:{tag} -->.*?<!-- /scss-deep:{tag} -->\n', '', s, flags=re.S)


def put(s, tag, block, anchor, before=True):
    s = strip(s, tag)
    assert anchor in s, anchor
    return s.replace(anchor, block + anchor if before else anchor + '\n' + block.rstrip('\n'), 1)


s = put(s, 'a', A, '    <section class="py-5" id="intro">')
# Comparison goes just before the "Frequently Asked Questions" banner section.
s = strip(s, 'b')
i = s.rfind('    <section class="parallax">', 0, s.index('Frequently Asked Questions (FAQs)'))
s = s[:i] + B + s[i:]
s = re.sub(r'<!-- scss-deep:faq -->.*?<!-- /scss-deep:faq -->', '', s, flags=re.S)
s = s.replace('three years\n                        after maturity.</p>\n\n',
              'three years\n                        after maturity.</p>\n', 1)
s = put(s, 'faq', FAQ.rstrip('\n'), 'three years\n                        after maturity.</p>', before=False)
# Fix the joint-account wording: SCSS can be held jointly only with a spouse.
s = s.replace('either individually or jointly with another senior citizen.',
              'either individually or jointly with your spouse.')
s = re.sub(r'Yes, senior citizens can open a joint SCSS account with another senior\s+citizen\.',
           'Yes, but only with your spouse.', s)
s = re.sub(r'"dateModified": "[^"]*"', '"dateModified": "2026-12-27T10:00:00+05:30"', s, count=1)
open(F, 'w', encoding='utf-8').write(s)
print('SCSS', R, 'MIS', MIS, 'TD5', TD5, Q)
