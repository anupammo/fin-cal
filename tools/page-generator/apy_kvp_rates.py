"""Figures for the Hindi and Bengali APY and KVP pages (p_apy_kvp_hi.py, p_apy_kvp_bn.py).

Nothing here is typed in by hand:
- APY: the PFRDA contribution chart is read from the English apy-calculator.html calculator script (npsCalc()),
  the same way apy_kvp_deep.py reads it, and cross-checked against the chart coded in the hi/bn calculator.
- KVP: rate, doubling months and quarter are read from the English kvp-calculator.html rate-check line;
  NSC and Post Office TD (5 years) rates from their English pages' rate-check lines.
"""
import os, re
from base import REPO, HI_MONTHS, BN_MONTHS
from mis_rates import inr, pct


def _read(page):
    return open(os.path.join(REPO, page), encoding='utf-8').read()


# ------------------------------------------------------------------ APY
_apy = _read('apy-calculator.html')
_js = _apy[_apy.index('function npsCalc()'):]
_js = _js[:_js.index('document.getElementById("pminv")')]
PENS = (1000, 2000, 3000, 4000, 5000)
assert [int(x) for x in re.findall(r'invdisp == (\d+)', _js)] == list(PENS[:4]), 'pension branches changed'
_pairs = [(int(a), int(v)) for a, v in re.findall(r'age == (\d+)\) \{\s*invpm = (\d+);', _js)]
assert len(_pairs) == 23 * 5, len(_pairs)
CHART = {}
for _k, _p in enumerate(PENS):
    _grp = _pairs[_k * 23:(_k + 1) * 23]
    assert [a for a, _ in _grp] == list(range(18, 41)), _p
    for _a, _v in _grp:
        CHART[(_a, _p)] = _v
assert (CHART[(18, 5000)], CHART[(25, 5000)], CHART[(40, 5000)]) == (210, 376, 1454), 'chart cross-check'
# corpus returned to the nominee, from the English chart's own header (₹1.70 lakh ... ₹8.50 lakh)
assert '<strong>₹8.50</strong> lakh of Corpus return' in _apy and '<strong>₹1.70</strong> lakh of Corpus return' in _apy
CORPUS = {p: p * 170 for p in PENS}
AGES = (18, 20, 25, 30, 35, 40)


def apy_paid(a, p):
    """Total paid from joining age a until 60, monthly."""
    return CHART[(a, p)] * 12 * (60 - a)


def check_calc_chart(script):
    """The hi/bn calculator (regional2.py) has its own copy of the chart: it must equal the English one."""
    import json
    m = re.search(r'"chart": (\{.*?\]\})', script)
    ch = json.loads(m.group(1))
    assert {(int(a), PENS[i]): v for a, vs in ch.items() for i, v in enumerate(vs)} == CHART, 'hi/bn calculator chart differs'


# ------------------------------------------------------------------ KVP
_kvp = _read('kvp-calculator.html')
_m = re.search(r'Current rate: <b>([\d.]+)% a year \(money doubles in (\d+) months\)</b> for ([A-Z][a-z]+)–([A-Z][a-z]+) (\d{4})', _kvp)
R, MO = float(_m.group(1)), int(_m.group(2))
NSC = float(re.search(r'Current rate: <b>([\d.]+)% a year', _read('national-savings-certificate-nsc-calculator.html')).group(1))
TD5 = float(re.search(r'([\d.]+)% \(5 years\)', _read('post-office-time-deposit-td-calculator.html')).group(1))
_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
_QY = int(_m.group(5))
DEPOSITS = (10000, 50000, 100000, 500000, 1000000)
NSC5 = 100000 * (1 + NSC / 100) ** 5   # ₹1 lakh in NSC after 5 years, compounded yearly


def months(lang):
    return HI_MONTHS if lang == 'hi' else BN_MONTHS


def quarter(lang):
    """'अक्टूबर–दिसंबर 2026' (Western digits)."""
    m = months(lang)
    return f'{m[_EN.index(_m.group(3))]}–{m[_EN.index(_m.group(4))]} {_QY}'


def ym(lang):
    """Doubling period as years + months, e.g. '9 साल 7 महीने'."""
    y, mo = divmod(MO, 12)
    if lang == 'hi':
        return f'{y} साल {mo} महीने' if mo else f'{y} साल'
    return f'{y} বছর {mo} মাস' if mo else f'{y} বছর'


def example(lang):
    """A certificate bought on 1 December of the quarter's year, and its maturity date."""
    m = months(lang); em = 12 + MO
    return f'1 {m[11]} {_QY}', f'1 {m[(em - 1) % 12]} {_QY + (em - 1) // 12}'


def lakh(p, lang):
    if p < 100000:
        return inr(p)
    return f'₹{p / 100000:g} ' + ('लाख' if lang == 'hi' else 'লাখ')


def table(head, rows, hide=()):
    """Like regional.table, but hides any number of columns on phones."""
    def cls(i):
        c = ('text-end' if i else '') + (' d-none d-sm-table-cell' if i in hide else '')
        return f' class="{c.strip()}"' if c.strip() else ''
    th = ''.join(f'<th{cls(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td{cls(i)}>{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'''                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
'''
