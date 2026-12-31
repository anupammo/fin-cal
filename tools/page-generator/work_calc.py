"""Figures for the Hindi and Bengali HRA, EPF and gratuity pages (p_hra_hi/bn.py, p_epf_hi/bn.py, p_gratuity_hi/bn.py).

The maths is the English tax_deep_a.py maths, which mirrors the calculators on these pages (regional3.py):
- HRA: least of (a) HRA received, (b) rent − 10% of basic + DA, (c) 50% (metro) / 40% of basic + DA, all for the year.
- EPF: tax_deep_a.epf_sim (12% employee; employer 12% minus EPS 8.33% of basic capped at ₹15,000; interest monthly
  on the running balance, credited yearly). The rate and FY are read from the English EPF page's rate field,
  exactly as tax_deep_a.py reads them.
- Gratuity: 15/26 × years (part-year of more than 6 months counts) for covered employers, 15/30 otherwise,
  capped at ₹20 lakh.
"""
import os, re
from base import REPO
from mis_rates import inr

_cwd = os.getcwd()
import tax_deep_a as _A  # noqa: E402  (it chdirs to the repo root on import)
os.chdir(_cwd)

# ---------------------------------------------------------------- HRA
# (city, monthly basic + DA, HRA, rent, %): the English page's three examples
HRA_EX = [('Kolkata', 30000, 10000, 15000, 50), ('Mumbai', 50000, 20000, 20000, 50), ('Lucknow', 100000, 50000, 55000, 40)]
CITY = {'hi': {'Kolkata': 'कोलकाता', 'Mumbai': 'मुंबई', 'Lucknow': 'लखनऊ'},
        'bn': {'Kolkata': 'কলকাতা', 'Mumbai': 'মুম্বই', 'Lucknow': 'লখনউ'}}


def hra(b, h, r, p, months=12):
    """(a, b, c, exempt, taxable) for the year, as the calculator works it out."""
    b, h, r = b * months, h * months, r * months
    a, bb, c = h, max(0, r - b * 0.10), b * p / 100
    ex = min(a, bb, c)
    return a, bb, c, ex, h - ex


def least(x):
    return '(a)' if x[3] == x[0] else '(b)' if x[3] == x[1] else '(c)'


HRA_RES = [hra(b, h, r, p) for _, b, h, r, p in HRA_EX]
assert [x[3] for x in HRA_RES] == [120000, 180000, 480000], HRA_RES  # same as the English page
BLR50, BLR40 = hra(80000, 40000, 45000, 50), hra(80000, 40000, 45000, 40)
PAY50 = hra(50000, 20000, 20000, 50)

# ---------------------------------------------------------------- EPF
_en = open(os.path.join(REPO, 'epf-calculator.html'), encoding='utf-8').read()
_m = re.search(r'<div class="form-text">([\d.]+)% declared for FY (\d{4}-\d{2})\.</div>', _en)
EPF_R, EPF_FY = float(_m.group(1)), _m.group(2)
assert float(re.search(r'id="rate" data-sync="rateR"\s+min="0" step="any" value="([\d.]+)"', _en).group(1)) == EPF_R


def epf(basic, years, rate=EPF_R, inc=0.0):
    """(balance, own contribution, employer's EPF share, interest): the regional3 EPF calculator's steps, no opening balance."""
    r, b0 = rate / 100, basic
    bal = ee_t = er_t = int_t = 0.0
    for _ in range(years):
        interest = 0.0
        for _m in range(12):
            ee = basic * 0.12
            er = basic * 0.12 - min(basic, 15000) * 0.0833
            bal += ee + er
            interest += bal * r / 12
            ee_t += ee; er_t += er
        bal += interest; int_t += interest
        basic *= 1 + inc
    ref = _A.epf_sim(b0, years, r, inc)
    assert abs(ref[0] - bal) < 1e-6 and abs(ref[1] - ee_t) < 1e-6, (ref, bal, ee_t)
    return bal, ee_t, er_t, int_t


EPF_SAL, EPF_YRS = (15000, 25000, 50000, 100000), (10, 20, 30)


def short(n, lang):
    """₹ in lakh/crore, 2 decimals (same as tax_deep_a.short), words in Hindi or Bengali."""
    lakh, crore = ('लाख', 'करोड़') if lang == 'hi' else ('লাখ', 'কোটি')
    if n >= 1e7:
        return f'₹{n / 1e7:.2f} {crore}'
    if n >= 1e5:
        return f'₹{n / 1e5:.2f} {lakh}'
    return inr(n)


assert _A.short(epf(25000, 20)[0]) == short(epf(25000, 20)[0], 'hi').replace('लाख', 'lakh')

# ---------------------------------------------------------------- gratuity
G_CAP = 2000000
G_SAL, G_YRS = (30000, 50000, 100000, 200000), (5, 10, 20, 30)


def grat(sal, y, mo=0, covered=True):
    """Uncapped amount, as the calculator's 'raw' figure."""
    years = y + (1 if covered and mo > 6 else 0)
    return sal * 15 * years / (26 if covered else 30)


def gcell(v):
    return f'{min(v, G_CAP) / 1e5:.2f}' + ('*' if v > G_CAP else '')


G_OVER = [(s, y) for s in G_SAL for y in G_YRS if grat(s, y) > G_CAP]
