"""Rates and helpers for the Hindi and Bengali Post Office TD and RD pages (p_td_hi/bn.py, p_rd_hi/bn.py).

Every rate is read from the English pages' rate-check lines, as po_td_rd_deep.py does, so the numbers move with
the site: TD (1/2/3/5 years), RD (5 years), and MIS, NSC and SCSS for the comparisons. Number helpers come from
mis_rates.py.
"""
import re
from mis_rates import _read, inr, pct, R as MIS, SC
from base import HI_MONTHS, BN_MONTHS

_td = re.search(r'Current rate: <b>([^<]*)</b> for ([A-Z][a-z]+)–([A-Z][a-z]+) (\d{4})',
                _read('post-office-time-deposit-td-calculator.html'))
TDR = {int(y): float(r) for r, y in re.findall(r'([\d.]+)% \((\d) years?\)', _td.group(1))}
assert sorted(TDR) == [1, 2, 3, 5], TDR
RDR = float(re.search(r'Current rate: <b>([\d.]+)% a year \(5-year RD\)', _read('post-office-rd-calculator.html')).group(1))
NSC = float(re.search(r'Current rate: <b>([\d.]+)%', _read('national-savings-certificate-nsc-calculator.html')).group(1))
_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
_rd_q = re.search(r'\(5-year RD\)</b> for ([A-Z][a-z]+)–([A-Z][a-z]+) (\d{4})', _read('post-office-rd-calculator.html'))
assert _rd_q.groups() == _td.groups()[1:], 'TD and RD rate-check lines are for different quarters'


def quarter(lang):
    """'अक्टूबर–दिसंबर 2026' / 'অক্টোবর–ডিসেম্বর 2026' (Western digits)."""
    m = HI_MONTHS if lang == 'hi' else BN_MONTHS
    return f'{m[_EN.index(_td.group(2))]}–{m[_EN.index(_td.group(3))]} {_td.group(4)}'


def eff(r):
    """Effective yearly rate of a TD rate compounded quarterly and paid once a year."""
    return (1 + r / 400) ** 4 - 1


def pay(p, n):
    """Yearly TD payout on deposit p for an n-year term, rounded to the rupee (as the calculator shows)."""
    return round(p * eff(TDR[n]))


def rd_value(p, r=RDR, n=60):
    """RD maturity: each instalment compounds quarterly for the months it stays deposited (same as the calculator)."""
    return sum(p * (1 + r / 400) ** (4 * (n - k + 1) / 12) for k in range(1, n + 1))


def lakh(p, word):
    return f'₹{p / 100000:g} {word}'


TD_DEPOSITS = (100000, 500000, 1000000)
TD_TERMS = (1, 2, 3, 5)
RD_MONTHLY = (500, 1000, 2000, 5000, 10000)
assert inr(rd_value(1000, 6.7)) == '₹71,366' and inr(rd_value(5000, 6.7)) == '₹3,56,829'
