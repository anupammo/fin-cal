"""Figures for the Hindi and Bengali salary, TDS and capital gains pages (p_salary_hi/bn, p_tds_hi/bn, p_cg_hi/bn).

Same sources and maths as tax_deep_b.py, which upgraded the English pages:
- Salary: the in-hand table is computed by calc-core.js (NG.computeTax) through node, with the calculator's default
  inputs (basic 50% of CTC, PF on full basic, employer PF and gratuity in CTC, professional tax ₹200 a month), so the
  table always matches the calculator and follows any change to the shared slabs.
- TDS: rates and thresholds of the English tds-calculator.html (from 1 April 2025); the worked table uses the same
  rule as the hi/bn calculator in regional3.py (no PAN: twice the rate or 20%, whichever is higher).
- Capital gains: equity STCG 20%, LTCG 12.5% above ₹1.25 lakh, from 23 July 2024; 4% cess.
"""
import json, math, os, re, subprocess
from base import REPO

# ---------------------------------------------------------------- numbers
def inr(n):
    n = math.floor(n + 0.5); s = str(abs(n))  # half-up, as Math.round in the calculators
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


def lakh(n, word):
    return f'₹{n / 100000:g} {word}'


# ---------------------------------------------------------------- salary
NODE = r'''
const NG = require(process.argv[1]);
const out = [];
for (const ctc of [600000, 1000000, 1500000, 2500000]) {
  // Same steps and defaults as calc() in regional3.py / salary-calculator.html.
  const basic = ctc * 50 / 100, pfWage = basic, erPf = pfWage * 0.12, grat = basic * 0.0481;
  const gross = Math.max(0, ctc - erPf - grat), eePf = Math.min(pfWage * 0.12, gross), pt = Math.min(200 * 12, 2500);
  const row = { ctc, basic, erPf, grat, gross, eePf, pt };
  for (const reg of ['new', 'old']) {
    const t = NG.computeTax(reg, { gross, salaried: true, profTax: pt, ded80C: eePf });
    const inHand = Math.max(0, gross - eePf - pt - t.total);
    row[reg] = { tax: t.total, taxable: t.taxable, inHand: inHand, month: Math.round(inHand / 12) };
  }
  out.push(row);
}
console.log(JSON.stringify(out));
'''
SAL = {r['ctc']: r for r in json.loads(subprocess.run(
    ['node', '-e', NODE, os.path.join(REPO, 'calc-core.js')], capture_output=True, text=True, check=True).stdout)}
SAL_CTCS = (600000, 1000000, 1500000, 2500000)

# ---------------------------------------------------------------- TDS
# (key, rate %, threshold ₹, 'y' yearly / 'm' a month / 'b' a bill) — the hi/bn calculator's options (regional3.py)
TDS_K = {'int': (10, 50000), 'intsr': (10, 100000), 'rent': (10, 50000), 'rentind': (2, 50000), 'prof': (10, 50000),
         'tech': (2, 50000), 'comm': (2, 20000), 'con1': (1, 30000), 'con2': (2, 30000), 'div': (10, 10000),
         'prop': (1, 5000000)}


def tds(kind, amt, pan=True):
    """Same rule as the hi/bn calculator."""
    rate, thr = TDS_K[kind]
    rate = rate if pan else max(rate * 2, 20)
    on = amt >= thr if kind == 'prop' else amt > thr
    return amt * rate / 100 if on else 0


# Worked examples: (calculator option, amount)
TDS_EX = [('int', 80000), ('intsr', 80000), ('rent', 60000), ('rentind', 60000), ('prof', 100000),
          ('comm', 25000), ('con1', 50000), ('div', 15000), ('prop', 6000000)]

# ---------------------------------------------------------------- capital gains
LTCG_EQ, STCG_EQ, EXEMPT, CESS = 0.125, 0.20, 125000, 0.04
lt = lambda g: max(0, g - EXEMPT) * LTCG_EQ
st = lambda g: g * STCG_EQ
CG_GAINS = (100000, 300000, 1000000)
# Indexation example: land/building bought before 23 July 2024 (resident individual/HUF). CII 2015-16 = 254, 2025-26 = 376.
BUY, SELL, CII0, CII1 = 4000000, 10000000, 254, 376
IDX_COST = BUY * CII1 / CII0
T_IDX, T_FLAT = (SELL - IDX_COST) * 0.20, (SELL - BUY) * 0.125

# Checks against the English pages' figures
assert inr(lt(300000)) == '₹21,875' and inr(lt(300000) * 1.04) == '₹22,750'
assert inr(T_FLAT) == '₹7,50,000' and T_FLAT <= T_IDX


def check_english():
    """The salary table must equal the English page's (both come from calc-core.js)."""
    s = open(os.path.join(REPO, 'salary-calculator.html'), encoding='utf-8').read()
    for c in SAL_CTCS:
        r = SAL[c]
        row = f'<th scope="row">₹{c / 100000:g} lakh</th>'
        i = s.index(row)
        tr = s[i:s.index('</tr>', i)]
        for v in (inr(r['gross']), inr(r['new']['tax']), inr(r['new']['month']), inr(r['old']['month'])):
            if v not in tr:
                print(f'WARNING: hi/bn salary table differs from salary-calculator.html for CTC {c}: {v} (re-run tax_deep_b.py?)')


check_english()
