"""Deeper English Sovereign Gold Bond page (sgb-calculator.html).

Adds: a call-out to the SGB redemption calculator, a "when can I redeem" table by purchase year, a "total gain on
10 grams" table at a few redemption prices (example issue price, clearly labelled), and FAQs. Also rewrites the
stale bits that read as if new SGBs were still on sale (no new series since February 2024).

No gold price or series issue price is invented here: the gain table uses an example ₹5,000/g issue price and round
redemption prices. Tax wording matches hi/sgb-calculator.html and sgb-redemption-calculator.html.

Idempotent: blocks sit between <!-- sgb-deep:* --> markers and are replaced on re-run; text fixes check first.
Run, then:  python3 tools/sync-faq-schema.py --fix sgb-calculator.html
"""
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
F = 'sgb-calculator.html'
assert os.path.exists('sgb-redemption-calculator.html')
NOW_FY = 2026  # FY 2026-27 (the page date, December 2026)


def inr(n):
    n = int(round(n)); s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


fy = lambda y: f'{y}-{str(y + 1)[2:]}'


def status(y):
    if y + 8 < NOW_FY:
        return 'Matured'
    if y + 8 == NOW_FY:
        return 'Matured or maturing this year'
    if y + 5 < NOW_FY:
        return 'Early redemption open'
    if y + 5 == NOW_FY:
        return 'Early redemption open or opening this year'
    return f'Early redemption from {fy(y + 5)}'


red_rows = ''.join(
    f'<tr><th scope="row" class="text-nowrap">{fy(y)}</th><td class="text-nowrap">{fy(y + 5)}</td><td class="text-nowrap">{fy(y + 8)}</td><td class="d-none d-sm-table-cell">{status(y)}</td></tr>'
    for y in range(2015, 2024))

ISSUE, G = 5000, 10
COST = ISSUE * G
INT = round(G * ISSUE * 0.025 * 8)  # ₹10,000
gain_rows = ''.join(
    f'<tr><th scope="row" class="text-nowrap">{inr(p)}</th><td>{inr(p * G)}</td><td>{inr(p * G + INT)}</td>'
    f'<td><b>{inr(p * G + INT - COST)}</b></td>'
    f'<td class="d-none d-md-table-cell">{(p * G + INT - COST) / COST * 100:.0f}%</td></tr>'
    for p in (9000, 11000, 13000, 15000))

A = '''<!-- sgb-deep:a -->
    <section class="mt-4" id="sgb-redeem-callout">
        <div class="container">
            <div class="alert alert-warning border-0 shadow-sm lead fs-6 mb-0" role="note">
                <b>Redeeming soon?</b> See exactly what RBI will pay and the tax after 1 April 2026 with the
                <a href="/sgb-redemption-calculator" class="alert-link">SGB redemption calculator</a>.
            </div>
        </div>
    </section>
<!-- /sgb-deep:a -->
'''

B = f'''<!-- sgb-deep:b -->
    <section class="my-5" id="sgb-when-redeem">
        <div class="container">
            <div class="row">
                <div class="col-lg-6 col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-3 px-md-5">
                            <h2 class="h3 my-3">When can I redeem my SGB?</h2>
                            <p class="lead fs-6">Every SGB runs for 8 years. You can ask RBI to redeem it early once 5 years have passed. Find the financial year you bought in:</p>
                            <div class="table-responsive">
                                <table class="table table-sm lead fs-6 align-middle">
                                    <thead><tr><th scope="col">Bought in FY</th><th scope="col">Early exit from FY</th><th scope="col">Matures in FY</th><th scope="col" class="d-none d-sm-table-cell">Status (Dec 2026)</th></tr></thead>
                                    <tbody>{red_rows}</tbody>
                                </table>
                            </div>
                            <p class="small text-muted mb-0">Exact dates count from the bond's issue date, printed on your RBI certificate of holding or demat statement, not from the day you paid. Early redemption happens only on the half-yearly interest dates, and you must apply in advance through your bank, post office, broker or RBI Retail Direct. The first SGB series was issued in 2015-16 and the last in 2023-24.</p>
                        </div>
                    </div>
                </div>
                <div class="col-lg-6 col-12">
                    <div class="card shadow border-0 my-4">
                        <div class="card-body px-3 px-md-5">
                            <h2 class="h3 my-3">Total gain on 10 grams by redemption price</h2>
                            <p class="lead fs-6"><b>Example only:</b> 10 grams bought at an issue price of {inr(ISSUE)} per gram ({inr(COST)} paid), held for the full 8 years. RBI price is the redemption price per gram. Total gain = gold value + interest − {inr(COST)}. Interest at 2.5% a year on the issue price comes to {inr(INT)}.</p>
                            <div class="table-responsive">
                                <table class="table table-sm lead fs-6 align-middle">
                                    <thead><tr><th scope="col">RBI price / g</th><th scope="col">Gold value</th><th scope="col">With interest</th><th scope="col">Total gain</th><th scope="col" class="d-none d-md-table-cell">Gain %</th></tr></thead>
                                    <tbody>{gain_rows}</tbody>
                                </table>
                            </div>
                            <p class="small text-muted mb-0">Your own issue price is on your certificate; the redemption price is set by RBI as the simple average of IBJA 999 gold prices for the 3 business days before the redemption date. If you bought in the original RBI issue and hold to maturity, the gold gain is tax-free. The 2.5% interest is taxed at your slab every year. Bonds bought on the exchange, and early redemptions, are taxed from 1 April 2026 (12.5% long-term capital gain).</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
<!-- /sgb-deep:b -->
'''

FAQ = [
    ('When does my Sovereign Gold Bond mature?',
     'Exactly 8 years after its issue date. A bond issued in 2018-19 matures in 2026-27, and one issued in 2023-24 matures in 2031-32. RBI pays the maturity amount to your linked bank account automatically; you do not need to apply.'),
    ('When and how is the 2.5% SGB interest paid?',
     'Every six months, at 2.5% a year on the issue price (not on today\'s gold price). It is credited to the bank account linked to your bond. The last instalment is paid along with the maturity amount. The interest is taxable at your slab every year.'),
    ('Where can I find my SGB purchase price?',
     'On the RBI certificate of holding you received from your bank, post office or broker, or on your demat statement if the bonds are in demat form. RBI also announced the issue price of every series in a press release. If you bought on NSE or BSE, your contract note shows what you paid; the interest is still worked out on the original issue price.'),
    ('Can I still buy new Sovereign Gold Bonds?',
     'No. No new series has been issued since 2023-24 Series IV in February 2024. You can still buy older series that are listed on NSE or BSE through a demat account, at the market price. From 1 April 2026 the gain on bonds bought this way is taxable, even at maturity.'),
]
FAQ_HTML = '<!-- sgb-deep:faq -->\n' + ''.join(f'                    <p>{q}</p>\n                    <p class="lead fs-6">{a}</p>\n' for q, a in FAQ) + '<!-- /sgb-deep:faq -->\n'

# Stale text that read as if SGBs were still on sale. (old, new) pairs; replace only if old is present.
FIXES = [
    ('<h2 class="h4 my-5">Sovereign Gold Bond (SGB) issue dates 2023-24</h2>',
     '<h2 class="h4 my-5">The last SGB issues: 2023-24 series (closed)</h2>\n'
     '                    <p class="lead fs-6">These were the final four series. No new SGB has been issued since February 2024; this table is a record of past issue prices.</p>'),
    ('<tr class="fw-bold">\n                                    <th scope="row">4</th>', '<tr>\n                                    <th scope="row">4</th>'),
    ('rel="nofollow" target="_blank" class="text-dark">₹6263</a>', 'rel="nofollow" target="_blank">₹6263</a>'),
    ('<h2 class="h4 my-4">Sovereign Gold Bond SGB issue price 2023</h2>', '<h2 class="h4 my-4">How the SGB issue price was set</h2>'),
    ('''<p class="lead fs-6">Discover the exclusive details of Sovereign Gold Bonds (SGB) 2023, where the
                        issue price is intricately linked to the Indian Rupees and determined by the simple average of
                        the closing price of 999 purity gold. This vital information is sourced from the India Bullion
                        and Jewellers Association Limited (IBJA) and is based on the last three working days of the week
                        preceding the subscription period.</p>''',
     '''<p class="lead fs-6">Each series had an issue price in rupees per gram. RBI set it as the simple average of the closing price of 999-purity gold published by the India Bullion and Jewellers Association (IBJA) for the last three working days of the week before the subscription window. The same kind of IBJA average is used today to set the redemption price.</p>'''),
    ('''<p class="lead fs-6">Investors looking to capitalize on this golden opportunity can enjoy a special
                        incentive. By subscribing online and opting for digital mode payments, they stand to benefit
                        from a reduced issue price, slashed by ₹50 per gram. Stay informed about SGB 2023 dates and make
                        the most of this lucrative investment opportunity.</p>''',
     '''<p class="lead fs-6">People who applied online and paid digitally got ₹50 per gram off the issue price. If you bought that way, your certificate shows the lower price; the 2.5% interest is still worked out on the issue price printed on it. The scheme is now closed to new buyers.</p>'''),
    ('<label for="goldp" class="form-label">Gold Price / gram</label>', '<label for="goldp" class="form-label">Issue price / gram (what you paid)</label>'),
    ('''for="sgb-disc">Discounted
                                            Price for online payment</label>''',
     '''for="sgb-disc">I bought online at issue
                                            (₹50/g off)</label>'''),
    ('min="5000" max="6500" step="1"\n                                            value="6199" id="goldp"', 'min="2500" max="6500" step="1"\n                                            value="6199" id="goldp"'),
    ('<span class="col">₹5000</span>\n                                            <span class="text-end col">₹6500</span>', '<span class="col">₹2500</span>\n                                            <span class="text-end col">₹6500</span>'),
    ('<h2 class="h4 my-4">Essential KYC Documentation for Sovereign Gold Bond (SGB) Investment</h2>', '<h2 class="h4 my-4">KYC for Sovereign Gold Bond holders</h2>'),
    ('''<h3 class="h5">Discover the KYC Requirements for Gold Purchases: Familiarize Yourself with the Norms
                    </h3>''', '<h3 class="h5">Keep your PAN and bank details up to date</h3>'),
    ('''<p class="lead fs-6">Unlock the key details on Know-Your-Customer (KYC) norms, aligning with the
                        standards set for physical gold transactions. To facilitate a seamless process, ensure you have
                        essential KYC documents such as Voter ID, Aadhaar card, PAN or TAN, and Passport. It's
                        imperative
                        that every application includes the mandatory 'PAN Number' issued by the Income Tax Department
                        to
                        both individuals and entities. Stay informed and compliant for a hassle-free experience in gold
                        transactions.</p>''',
     '''<p class="lead fs-6">When SGBs were on sale, every application needed KYC documents (Aadhaar, Voter ID, passport or PAN) and a PAN was compulsory. Interest, early redemption money and the maturity amount are all paid to the bank account recorded against your bond, so if you have changed banks, update it with the bank, post office or depository participant that holds your bonds before the next interest date. Nominee details can be updated the same way.</p>'''),
    ('''goals. So, if you're ready to start investing in gold and take advantage of the benefits offered
                        by SGB, start using an SGB investment calculator today!''',
     '''goals. If you already hold SGBs, use it with your issue price to see the interest you will earn, and the
                        redemption calculator to see what RBI will pay when you exit.'''),
]
OLD_FAQ_BUY = re.compile(r'\s*<p>Can I buy SGB multiple times in a year\?</p>\s*<p class="lead fs-6">An investor/trust can buy 4 Kg/20 Kg worth of gold every year as the ceiling\s*has been fixed on a fiscal year \(April-March\) basis\.</p>')
OLD_FAQ_NOW = re.compile(r'\s*<p>How can I buy SGB now\?</p>\s*<p class="lead fs-6">Only on the secondary market\.[^<]*</p>')

s = open(F, encoding='utf-8').read()


def put(s, tag, block, anchor):
    s = re.sub(rf'<!-- sgb-deep:{tag} -->.*?<!-- /sgb-deep:{tag} -->\n', '', s, flags=re.S)
    assert anchor in s, anchor
    return s.replace(anchor, block + anchor, 1)


s = put(s, 'a', A, '    <section class="mt-5" id="intro">')
s = put(s, 'b', B, '    <section class="my-3" id="internal-link-1">')
# FAQs: at the end of the existing visible FAQ list (before the closing </div> of its column)
s = re.sub(r'<!-- sgb-deep:faq -->.*?<!-- /sgb-deep:faq -->\n', '', s, flags=re.S)
s = OLD_FAQ_BUY.sub('', s)
s = OLD_FAQ_NOW.sub('', s)  # folded into "Can I still buy new Sovereign Gold Bonds?"
i = s.index('id="faqs"')
k = s.index('                </div>\n            </div>\n        </div>\n    </section>', i)
s = s[:k] + FAQ_HTML + s[k:]
for old, new in FIXES:
    if old in s:
        s = s.replace(old, new, 1)
    else:
        assert new in s, ('missing', old[:60])
# online-discount tick box: take ₹50 off the price entered instead of snapping to one series' price
OLDJS = """            if (checkbox.checked) {
                document.getElementById("goldp").value = 6149;
                document.getElementById("disp-goldp").innerHTML = 6149;
            } else {
                document.getElementById("goldp").value = 6199;
                document.getElementById("disp-goldp").innerHTML = 6199;
            }"""
NEWJS = """            var g = document.getElementById("goldp"), v = (+g.value || 0) + (checkbox.checked ? -50 : 50);
            g.value = v; document.getElementById("disp-goldp").innerHTML = g.value;"""
s = s.replace(OLDJS, NEWJS)
s = re.sub(r'"dateModified": "[^"]+"', '"dateModified": "2026-12-27T10:00:00+05:30"', s, count=1)
open(F, 'w', encoding='utf-8').write(s)
print('sgb-calculator.html updated')
