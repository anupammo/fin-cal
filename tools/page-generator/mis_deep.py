"""Deeper Post Office MIS page: payout table, "how much to deposit" tool, MIS vs SCSS vs TD vs bank FD, retiree example.

Rates are read from the site's own rate-check lines (MIS, SCSS and Post Office TD pages), so the numbers here move
with them. Idempotent: re-running replaces the blocks between the <!-- mis-deep:* --> markers.
"""
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
F = 'post-office-monthly-income-scheme-calculator.html'


def rate(page, pat):
    s = open(page, encoding='utf-8').read()
    return float(re.search(pat, s).group(1))


R = rate(F, r'Current rate: <b>([\d.]+)%')
SC = rate('senior-citizens-savings-scheme-scss-calculator.html', r'Current rate: <b>([\d.]+)%')
TD5 = rate('post-office-time-deposit-td-calculator.html', r'([\d.]+)% \(5 years\)')
Q = re.search(r'for ([A-Z][a-z]+–[A-Z][a-z]+ \d{4})', open(F, encoding='utf-8').read()).group(1)


def inr(n):
    n = int(round(n)); s = str(n)
    if len(s) <= 3:
        return '₹' + s
    head, tail = s[:-3], s[-3:]
    head = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', head)
    return '₹' + head + ',' + tail


def lakh(n):
    v = n / 100000
    return f'₹{v:g} lakh'


mo = lambda p: p * R / 1200
rows = ''.join(
    f'<tr><th scope="row" class="text-nowrap">{lakh(p)}</th><td>{inr(mo(p))}</td><td>{inr(mo(p) * 12)}</td><td>{inr(mo(p) * 60)}</td><td class="d-none d-md-table-cell">{inr(p + mo(p) * 60)}</td>'
    f'<td class="d-none d-md-table-cell">{"Single or joint" if p <= 900000 else "Joint only"}</td></tr>'
    for p in (100000, 200000, 300000, 500000, 700000, 900000, 1000000, 1200000, 1500000))
need = lambda m: m * 1200 / R
goal_rows = ''.join(f'<li><b>{inr(m)} a month</b>: deposit about {inr(round(need(m), -3))}'
                    f'{"" if need(m) <= 900000 else " (joint account)" if need(m) <= 1500000 else " — above the ₹15 lakh MIS limit; see the retiree plan below"}</li>'
                    for m in (2000, 3000, 5000, 8000, 10000))
sc_q = 1500000 * SC / 400
A = f'''<!-- mis-deep:a -->
    <section class="my-5" id="mis-payout">
        <div class="container">
            <div class="row">
                <div class="col-lg-7 col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-4 px-md-5">
                            <h2 class="h3 my-3">Post Office MIS monthly income table ({R:g}%, {Q})</h2>
                            <p class="lead fs-6">What each deposit pays you every month. You get the full deposit back after 5 years.</p>
                            <div class="table-responsive">
                                <table class="table table-sm lead fs-6 align-middle">
                                    <thead><tr><th scope="col">Deposit</th><th scope="col">Monthly income</th><th scope="col">Yearly income</th><th scope="col">Interest in 5 years</th><th scope="col" class="d-none d-md-table-cell">Total received</th><th scope="col" class="d-none d-md-table-cell">Account</th></tr></thead>
                                    <tbody>{rows}</tbody>
                                </table>
                            </div>
                            <p class="small text-muted mb-0">Monthly income = deposit × {R:g}% ÷ 12, rounded to the rupee. Limits: ₹9 lakh in a single account, ₹15 lakh in a joint account (up to 3 adults). Your share of a joint account counts toward your own ₹9 lakh.</p>
                        </div>
                    </div>
                </div>
                <div class="col-lg-5 col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-4 px-md-5">
                            <h2 class="h3 my-3">How much to deposit for the income you need</h2>
                            <label for="misGoal" class="form-label">Monthly income you want (₹)</label>
                            <input type="number" id="misGoal" class="form-control fs-5" min="100" max="100000" step="100" value="5000" inputmode="numeric">
                            <p class="lead fs-6 mt-3 mb-1" id="misGoalOut" aria-live="polite"></p>
                            <p class="small text-muted" id="misGoalNote"></p>
                            <ul class="lead fs-6 ps-3 mb-0">{goal_rows}</ul>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
    <script>
    (function(){{var R={R},i=document.getElementById('misGoal'),o=document.getElementById('misGoalOut'),n=document.getElementById('misGoalNote'),t;
    function f(x){{return '₹'+Math.round(x).toLocaleString('en-IN')}}
    function u(){{var m=+i.value||0,d=Math.ceil(m*1200/R/1000)*1000;o.innerHTML='Deposit needed: <b>'+f(d)+'</b>';
    n.textContent=d<=900000?'Fits in a single account (limit ₹9 lakh).':d<=1500000?'Needs a joint account (limit ₹15 lakh).':'Above the MIS limit (₹15 lakh in a joint account). Add SCSS if you are 60 or older, or a bank FD with monthly payout.';
    clearTimeout(t);t=setTimeout(function(){{if(window.gtag)gtag('event','mis_goal_calc',{{monthly:m}})}},1500)}}
    i.addEventListener('input',u);u()}})();
    </script>
<!-- /mis-deep:a -->
'''
B = f'''<!-- mis-deep:b -->
    <section class="my-5" id="mis-vs-fd-scss">
        <div class="container">
            <div class="row">
                <div class="col-12">
                    <h2 class="h3 my-4">MIS vs SCSS vs Post Office TD vs bank FD</h2>
                    <p class="lead fs-6">All four suit someone who wants steady income. They differ in who can open them, how often they pay and how they are taxed.</p>
                    <div class="table-responsive">
                        <table class="table table-sm lead fs-6 align-middle">
                            <thead><tr><th scope="col"></th><th scope="col">Post Office MIS</th><th scope="col">SCSS</th><th scope="col">Post Office TD (5 years)</th><th scope="col">Bank FD</th></tr></thead>
                            <tbody>
                                <tr><th scope="row">Interest ({Q})</th><td>{R:g}%</td><td>{SC:g}%</td><td>{TD5:g}%</td><td>Varies by bank — <a href="/bank-fd-calculator">compare 11 banks</a></td></tr>
                                <tr><th scope="row">Paid out</th><td>Every month</td><td>Every quarter</td><td>Every year</td><td>Monthly, quarterly or at maturity (monthly payout pays a little less)</td></tr>
                                <tr><th scope="row">Who can open</th><td>Any resident adult; a minor through a guardian</td><td>60 and above (some retirees from 55, defence from 50)</td><td>Any resident</td><td>Anyone</td></tr>
                                <tr><th scope="row">Limit</th><td>₹9 lakh single, ₹15 lakh joint</td><td>₹30 lakh</td><td>No upper limit</td><td>No upper limit</td></tr>
                                <tr><th scope="row">Lock-in</th><td>5 years; exit after 1 year with a 1–2% deduction</td><td>5 years, can extend by 3; early exit with a penalty</td><td>5 years for the tax benefit</td><td>Your choice, 7 days to 10 years</td></tr>
                                <tr><th scope="row">Section 80C</th><td>No</td><td>Yes (old tax regime)</td><td>Yes (old tax regime)</td><td>Only the 5-year tax-saver FD</td></tr>
                                <tr><th scope="row">Interest taxed</th><td>Yes, at your slab; no TDS</td><td>Yes; TDS above the yearly limit (Form 15H can stop it)</td><td>Yes, at your slab</td><td>Yes; TDS above the yearly limit</td></tr>
                                <tr><th scope="row">Safety</th><td colspan="3">Backed by the Government of India</td><td>Insured up to ₹5 lakh per bank (DICGC)</td></tr>
                            </tbody>
                        </table>
                    </div>
                    <h3 class="h4 mt-4">Which one to pick</h3>
                    <ul class="lead fs-6">
                        <li><b>You need money every month and are under 60:</b> MIS is the simplest government-backed choice.</li>
                        <li><b>You are 60 or older:</b> SCSS usually pays more and gives 80C under the old regime; it pays quarterly, so pair it with MIS for monthly cash.</li>
                        <li><b>You don't need the income now:</b> an RD or a <a href="/post-office-time-deposit-td-calculator">Post Office TD</a> lets interest build up instead of paying it out. Many people send MIS interest into a <a href="/post-office-rd-calculator">Post Office RD</a>.</li>
                        <li><b>You want flexibility:</b> a <a href="/fixed-deposit-fd-calculator">bank FD</a> lets you pick any tenure; keep each bank under the ₹5 lakh insurance cover.</li>
                    </ul>
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-4 px-md-5">
                            <h3 class="h4 my-2">Example: a retired couple with ₹30 lakh</h3>
                            <ul class="lead fs-6 mb-2">
                                <li>₹15 lakh in a joint MIS: <b>{inr(mo(1500000))} every month</b>.</li>
                                <li>₹15 lakh in SCSS (in one spouse's name): <b>{inr(sc_q)} every quarter</b>, about {inr(sc_q / 3)} a month.</li>
                                <li>Together: about <b>{inr(mo(1500000) + sc_q / 3)} a month</b>, with all ₹30 lakh returned after 5 years.</li>
                            </ul>
                            <p class="small text-muted mb-0">At {Q} rates; your rate is fixed on the day you open the account. Both kinds of interest are taxable. Check with the <a href="/senior-citizens-savings-scheme-scss-calculator">SCSS calculator</a>.</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
<!-- /mis-deep:b -->
'''
FAQ = f'''<!-- mis-deep:faq -->
                    <p>How much monthly income will I get on ₹5 lakh in Post Office MIS?</p>
                    <p class="lead fs-6">At {R:g}%, ₹5 lakh pays {inr(mo(500000))} a month ({inr(mo(500000) * 12)} a year, {inr(mo(500000) * 60)} over 5 years). You get the ₹5 lakh back at maturity.</p>
                    <p>How much should I deposit in MIS to get ₹5,000 a month?</p>
                    <p class="lead fs-6">About {inr(round(need(5000), -3))} at {R:g}%. That fits in a single account, which allows up to ₹9 lakh.</p>
                    <p>What is the maximum monthly income from Post Office MIS?</p>
                    <p class="lead fs-6">At {R:g}%: {inr(mo(900000))} a month from a single account (₹9 lakh) and {inr(mo(1500000))} a month from a joint account (₹15 lakh).</p>
<!-- /mis-deep:faq -->
'''
s = open(F, encoding='utf-8').read()


def put(s, tag, block, anchor, before=True):
    s = re.sub(rf'<!-- mis-deep:{tag} -->.*?<!-- /mis-deep:{tag} -->\n', '', s, flags=re.S)
    assert anchor in s, anchor
    return s.replace(anchor, block + anchor if before else anchor + '\n' + block.rstrip('\n'), 1)


s = put(s, 'a', A, '    <section class="mt-5" id="introduction">')
s = put(s, 'b', B, '    <section class="mt-5" id="tax-benifit">')
s = put(s, 'faq', FAQ, '1% on\n                        deposit is applicable.</p>', before=False) if '1% on\n                        deposit is applicable.</p>' in s else put(s, 'faq', FAQ, 'deposit is applicable.</p>', before=False)
s = re.sub(r'Rates verified [^<]*· Source: India Post / Ministry of Finance', f'Rate for {Q} · Source: India Post / Ministry of Finance', s)
s = s.replace('"dateModified": "2024-05-29T10:00:00+05:30"', '"dateModified": "2026-12-27T10:00:00+05:30"')
if '<td>July 2024 – ' not in s:
    s = s.replace('<th>Interest rate</th>\n                                    </tr>',
                  f'<th>Interest rate</th>\n                                    </tr>\n                                    <tr>\n                                        <td>2024–2026</td>\n                                        <td>July 2024 – {Q.split("–")[1]}</td>\n                                        <td>{R:.2f}%</td>\n                                    </tr>', 1)
s = s.replace('Interest rate for MIS in Post Office (last 5 years)', 'Post Office MIS interest rate history')
open(F, 'w', encoding='utf-8').write(s)
print('MIS', R, 'SCSS', SC, 'TD5', TD5, Q)
