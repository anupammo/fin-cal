"""Search-snippet rewrite for the pages with the most Google impressions but few clicks (Search Console, 26 Dec 2026).

Titles and descriptions now use the words people actually search ("post office mis calculator", "sbi fd calculator",
"চক্রবৃদ্ধি মুনাফা", "वरिष्ठ नागरिक बचत योजना"), lead with the result the page gives, and drop stale or generic
wording. Also fixes two facts: the SCSS limit is ₹30 lakh (raised from ₹15 lakh in April 2023), and the SGB page no
longer advertises the February 2024 issue. The duplicate SCSS page now points its canonical at the main one.

Updates <title>, meta title/description, og: and twitter: tags. Run late in build_taxseason.sh. Safe to re-run.
"""
import html, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

NS = ' Free, no sign-up.'
BANK = {'sbi': 'SBI', 'pnb': 'Punjab National Bank (PNB)', 'bob': 'Bank of Baroda (BOB)', 'boi': 'Bank of India (BOI)', 'ubi': 'Union Bank of India (UBI)'}
PROD_D = {
    'fd': '{b} fixed deposit calculator: enter amount, rate and tenure to see the maturity value and interest with quarterly compounding, plus the senior-citizen rate.' + NS,
    'rd': '{b} recurring deposit calculator: monthly instalment, rate and tenure give your maturity amount and interest, compounded quarterly as banks do.' + NS,
    'sb': '{b} savings account interest calculator: interest a month, a quarter and a year on any balance, and how much more an FD would pay.' + NS,
}
SNIP = {
    'post-office-monthly-income-scheme-calculator': (
        'Post Office MIS Calculator 2027: Monthly Income Scheme Payout',
        'Free POMIS calculator: enter your deposit to see the monthly income you get, total interest and maturity. Single account up to ₹9 lakh, joint up to ₹15 lakh.'),
    'senior-citizens-savings-scheme-scss-calculator': (
        'SCSS Calculator 2027: Senior Citizen Savings Scheme Interest',
        'Senior Citizen Savings Scheme calculator: quarterly and monthly interest, total interest and maturity on deposits up to ₹30 lakh, at the Post Office or a bank.'),
    'scss-interest-rate-calculator': (
        'SCSS Interest Rate Calculator: Senior Citizen Savings Scheme',
        'Senior Citizen Savings Scheme calculator: quarterly and monthly interest, total interest and maturity on deposits up to ₹30 lakh, at the Post Office or a bank.'),
    'sgb-calculator': (
        'SGB Calculator: Sovereign Gold Bond Returns & Redemption Value',
        'Sovereign Gold Bond calculator for existing holders: grams, issue price and today\'s gold price give your redemption value, 2.5% yearly interest and total return.'),
    'bank-balance-check': (
        'Bank Balance Check Number: Missed Call for SBI, Canara, PNB & More',
        'Missed-call and SMS balance check numbers for SBI, Canara Bank, PNB, Bank of Baroda, Bank of India, Indian Bank and more. Tap to call; no internet needed.'),
    'rd-calculator': (
        'RD Calculator 2027: Recurring Deposit Maturity & Interest (Any Bank)',
        'Recurring deposit calculator: enter the monthly instalment, rate and tenure to see the maturity amount and interest with quarterly compounding, for any bank.' + NS),
    'fixed-deposit-fd-calculator': (
        'FD Calculator 2027: Fixed Deposit Maturity & Interest (Any Bank)',
        'FD calculator: enter deposit, rate and tenure to see the maturity value and interest with quarterly compounding, the senior-citizen rate and TDS, for any bank.'),
    'sb-calculator': (
        'Savings Account Interest Calculator (Any Bank, Monthly & Yearly)',
        'Savings account interest calculator: interest per month, quarter and year on your balance at any bank\'s rate, and what an FD would pay instead.' + NS),
    'apy-calculator': (
        'APY Calculator 2027: Atal Pension Yojana Contribution by Age',
        'Atal Pension Yojana calculator: pick your age (18–40) and pension of ₹1,000–₹5,000 a month to see your monthly contribution until 60.' + NS),
    'kvp-calculator': (
        'KVP Calculator 2027: Kisan Vikas Patra Maturity & Doubling',
        'Kisan Vikas Patra calculator: see when your money doubles and the maturity value of any KVP deposit at the current Post Office rate.' + NS),
    'pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator': (
        'PMJJBY Calculator: ₹436 Premium & ₹2 Lakh Life Cover Explained',
        'Pradhan Mantri Jeevan Jyoti Bima Yojana calculator: yearly premium, ₹2 lakh life cover, age limits and how to join through your bank account.'),
    'post-office-time-deposit-td-calculator': (
        'Post Office TD Calculator 2027: Time Deposit Maturity & Interest',
        'Post Office Time Deposit calculator: maturity and interest for 1, 2, 3 and 5-year TDs, the yearly payout, and the 80C benefit on the 5-year TD.' + NS),
    'sbi-fd-calculator': ('SBI FD Calculator 2027: Maturity, Interest & Senior Citizen Rate', None),
    'sbi-rd-calculator': ('SBI RD Calculator 2027: Recurring Deposit Maturity & Interest', None),
    'sbi-sb-calculator': ('SBI Savings Account Interest Calculator 2027 (Monthly & Yearly)', None),
    'pnb-fd-calculator': ('PNB FD Calculator 2027: Punjab National Bank FD Maturity', PROD_D['fd'].format(b=BANK['pnb'])),
    'pnb-rd-calculator': ('PNB RD Calculator 2027: Punjab National Bank Recurring Deposit', PROD_D['rd'].format(b=BANK['pnb'])),
    'pnb-sb-calculator': ('PNB Savings Account Interest Calculator 2027 (Monthly & Yearly)', PROD_D['sb'].format(b=BANK['pnb'])),
    'bob-fd-calculator': ('Bank of Baroda FD Calculator 2027: BOB FD Maturity & Interest', PROD_D['fd'].format(b=BANK['bob'])),
    'bob-rd-calculator': ('Bank of Baroda RD Calculator 2027: BOB Recurring Deposit', PROD_D['rd'].format(b=BANK['bob'])),
    'bob-sb-calculator': ('Bank of Baroda Savings Interest Calculator 2027 (BOB SB)', PROD_D['sb'].format(b=BANK['bob'])),
    'boi-fd-calculator': ('Bank of India FD Calculator 2027: BOI FD Maturity & Interest', PROD_D['fd'].format(b=BANK['boi'])),
    'boi-rd-calculator': ('Bank of India RD Calculator 2027: BOI Recurring Deposit', PROD_D['rd'].format(b=BANK['boi'])),
    'boi-sb-calculator': ('Bank of India Savings Interest Calculator 2027 (BOI SB)', PROD_D['sb'].format(b=BANK['boi'])),
    'ubi-fd-calculator': ('Union Bank FD Calculator 2027: UBI Fixed Deposit Maturity', PROD_D['fd'].format(b=BANK['ubi'])),
    'ubi-rd-calculator': ('Union Bank RD Calculator 2027: UBI Recurring Deposit', PROD_D['rd'].format(b=BANK['ubi'])),
    'ubi-sb-calculator': ('Union Bank Savings Interest Calculator 2027 (UBI SB)', PROD_D['sb'].format(b=BANK['ubi'])),
    'bn/compound-interest-calculator': (
        'চক্রবৃদ্ধি সুদ ও মুনাফার ক্যালকুলেটর (Compound Interest) — বাংলায় | Nivesguru', None),
    'hi/sgb-calculator': ('सॉवरेन गोल्ड बॉन्ड (बांड) कैलकुलेटर: SGB पर कुल कितना फ़ायदा? | Nivesguru', None),
    'hi/senior-citizens-savings-scheme-scss-calculator': ('वरिष्ठ नागरिक बचत योजना (SCSS) कैलकुलेटर 2027: कितना ब्याज? | Nivesguru', None),
}
BN_LEAD = 'চক্রবৃদ্ধি মুনাফা বা সুদ ক্যালকুলেটর:'
CANON = {'scss-interest-rate-calculator': 'senior-citizens-savings-scheme-scss-calculator'}
FIX = {  # factual fixes in page text
    'senior-citizens-savings-scheme-scss-calculator': [('a maximum of ₹15 lakh in the SCSS', 'a maximum of ₹30 lakh in the SCSS (raised from ₹15 lakh in April 2023)'),
                                                       ('Invest max of ₹15 lakh', 'Invest up to ₹30 lakh')],
    'scss-interest-rate-calculator': [('a maximum of ₹15 lakh in the SCSS', 'a maximum of ₹30 lakh in the SCSS (raised from ₹15 lakh in April 2023)'),
                                      ('Invest max of ₹15 lakh', 'Invest up to ₹30 lakh')],
}
done = {}


def attr(v):
    return html.escape(v, quote=True).replace('&#x27;', "'")


for slug, (title, desc) in SNIP.items():
    f = slug + '.html'
    h = open(f, encoding='utf-8', newline='').read(); o = h
    for a, b in FIX.get(slug, []):
        h = h.replace(a, b)
    t = attr(title)
    h = re.sub(r'<title>[^<]*</title>', f'<title>{t}</title>', h, count=1)
    h = re.sub(r'(<meta\s+(?:name|property)="(?:title|og:title|twitter:title)"\s+content=")[^"]*(")', lambda m: m.group(1) + t + m.group(2), h)
    if slug.startswith('bn/compound') and BN_LEAD not in h:
        h = re.sub(r'(<meta\s+(?:name|property)="(?:description|og:description|twitter:description)"\s+content=")চক্রবৃদ্ধি সুদ ক্যালকুলেটর:',
                   lambda m: m.group(1) + BN_LEAD, h)
    if desc:
        d = attr(desc)
        h = re.sub(r'(<meta\s+(?:name|property)="(?:description|og:description|twitter:description)"\s+content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), h)
    if slug in CANON:
        h = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="https://nivesguru.in/{CANON[slug]}"', h, count=1)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); done[slug] = 1

s = open('sitemap.xml', encoding='utf-8').read(); o = s
for slug in CANON:
    s = re.sub(r'<url>\s*<loc>https://nivesguru\.in/' + re.escape(slug) + r'</loc>.*?</url>\s*', '', s, flags=re.S)
if s != o:
    open('sitemap.xml', 'w', encoding='utf-8').write(s)
print('updated', len(done), 'pages')
