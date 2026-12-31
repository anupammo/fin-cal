#!/usr/bin/env python3
"""Plain, factual meta descriptions for older English pages.

Older generators and hand-written pages left marketing-style or out-of-date
descriptions ("Explore the significance of...", a 2024 SGB issue date). The
description also feeds the share-preview image (og_images.py), so it runs
just before that step. Sets <meta name=description>, og:description and
twitter:description; idempotent. Rates quoted here must match the page's own
"Current rate" line: update them together when rates change.
"""
import html, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

D = {
 'index': "Free money calculators for India: income tax, salary, SIP, PPF, FD, EMI, EPF and post office schemes. In English, Hindi and Bengali, with no sign-up.",
 'about-us': "About Nivesguru: free money calculators for India in English, Hindi and Bengali. No sign-up, no fees, and every calculation runs in your browser.",
 'contact-us': "Contact Nivesguru: send a question, feedback or a correction about any of our free money calculators for India.",
 'faq-page': "Answers to common questions about Nivesguru: what the calculators do, how accurate the results are, what is free and how your data is handled.",
 'services': "Services from the Nivesguru team: website development, SEO and digital marketing for businesses in India.",
 'terms-and-conditions': "Terms and conditions for using nivesguru.in and its free money calculators for India.",
 'privacy-policy': "How nivesguru.in handles your data: every calculation runs in your browser, plus what Google Analytics and AdSense collect and how to opt out.",
 'sitemap': "HTML sitemap of nivesguru.in: every calculator and guide in English, Hindi and Bengali on one page.",
 'capital-gain-tax-calculator': "Capital gains tax calculator for shares, mutual funds and property: short- or long-term, the tax under the rules from 23 July 2024, and ways to reduce it.",
 'compound-interest-calculator': "Compound interest calculator: how any amount grows with yearly, half-yearly, quarterly or monthly compounding, with the formula and a year-by-year table.",
 'simple-interest-calculator': "Simple interest calculator in rupees: interest and total amount for any principal, rate and period, with the formula and worked examples.",
 'inflation-calculator-india': "Inflation calculator for India: what today's money will be worth in future, how much you will need to keep the same buying power, and your real return.",
 'lumpsum-calculator-online': "Lumpsum calculator: what a one-time mutual fund investment may grow to at an assumed return, with a year-by-year table and how it compares with a SIP.",
 'systematic-investment-plan-sip-return-calculator': "SIP calculator: what a monthly mutual fund SIP may grow to at an assumed return, total invested versus gains, and a year-by-year table.",
 'swp-calculator-online': "SWP calculator: how long a lump sum lasts with monthly withdrawals, or how much you can take out each month, at an assumed return, year by year.",
 'tds-calculator': "TDS calculator: tax deducted at source on salary, FD interest, rent and other payments, the common TDS sections and rates, and how to get a refund.",
 'national-pension-system-nps-calculator': "NPS calculator: estimate your pension corpus at 60, the lump sum you can take, the monthly pension from the annuity, and 80CCD tax benefits.",
 'ppf-calculator': "PPF calculator: maturity value and interest on ₹500 to ₹1.5 lakh a year at 7.1% for 15 years, with extensions, a year-by-year table and the 80C deduction.",
 'sukanya-samriddhi-yojana-ssy-calculator': "Sukanya Samriddhi Yojana calculator: maturity value for your daughter at 8.2% a year on ₹250 to ₹1.5 lakh a year, with a yearly table and the 80C benefit.",
 'national-savings-certificate-nsc-calculator': "NSC calculator: maturity value and interest on National Savings Certificate at 7.7% a year, compounded yearly over 5 years, and the 80C deduction.",
 'post-office-monthly-income-scheme-mis-calculator': "Post Office MIS calculator: monthly income, total interest and maturity at 7.4% a year, paid monthly. Single account up to ₹9 lakh, joint up to ₹15 lakh.",
 'mahila-samman-savings-certificate-mssc-calculator': "Mahila Samman Savings Certificate calculator: maturity and interest at 7.5% a year on existing certificates. New deposits closed on 31 March 2025.",
 'pradhan-mantri-suraksha-bima-yojana-pmsby-calculator': "PMSBY calculator: ₹2 lakh accident cover for ₹20 a year for anyone aged 18 to 70 with a bank account. What it pays, who can join and how to claim.",
 'sovereign-gold-bond-calculator': "Sovereign Gold Bond calculator for existing holders: redemption value at today's gold price, 2.5% yearly interest and total return. No new issue since 2024.",
}

def esc(s): return html.escape(s, quote=False).replace('"', "&quot;")

def apply(path, desc):
    s = open(path, encoding='utf-8').read(); o = s; e = esc(desc)
    s, n = re.subn(r'<meta\s+name="description"\s+content="[^"]*"\s*/?>', f'<meta name="description" content="{e}">', s, count=1)
    if not n:
        s = s.replace('</title>', f'</title>\n    <meta name="description" content="{e}">', 1)
    s = re.sub(r'(<meta\s+property="og:description"\s+content=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), s)
    s = re.sub(r'(<meta\s+name="twitter:description"\s+content=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), s)
    if s != o: open(path, 'w', encoding='utf-8').write(s); return 1
    return 0

if __name__ == '__main__':
    bad = [k for k, v in D.items() if len(v) > 165]
    if bad: sys.exit('too long: %s' % bad)
    n = sum(apply(os.path.join(ROOT, k + '.html'), v) for k, v in D.items())
    print(f'desc_overrides: {len(D)} pages, {n} updated')
