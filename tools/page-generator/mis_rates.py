"""Rates and number helpers for the Hindi and Bengali Post Office MIS pages (p_mis_hi.py, p_mis_bn.py).

Rates are read from the English pages' rate-check lines, as mis_deep.py does, so they move with the site.
"""
import math, os, re
from base import REPO, HI_MONTHS, BN_MONTHS


def _read(page):
    return open(os.path.join(REPO, page), encoding='utf-8').read()


def _rate(page, pat):
    return float(re.search(pat, _read(page)).group(1))


R = _rate('post-office-monthly-income-scheme-calculator.html', r'Current rate: <b>([\d.]+)%')
SC = _rate('senior-citizens-savings-scheme-scss-calculator.html', r'Current rate: <b>([\d.]+)%')
TD5 = _rate('post-office-time-deposit-td-calculator.html', r'([\d.]+)% \(5 years\)')
_Q = re.search(r'for ([A-Z][a-z]+)–([A-Z][a-z]+) (\d{4})', _read('post-office-monthly-income-scheme-calculator.html'))
_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def quarter(lang):
    """'October–December 2026' in the page's language (Western digits)."""
    m = HI_MONTHS if lang == 'hi' else BN_MONTHS
    return f'{m[_EN.index(_Q.group(1))]}–{m[_EN.index(_Q.group(2))]} {_Q.group(3)}'


def inr(n):
    n = int(round(n)); s = str(n)
    if len(s) <= 3:
        return '₹' + s
    head, tail = s[:-3], s[-3:]
    return '₹' + re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', head) + ',' + tail


def pct(x):
    return f'{x:g}%'


def mo(p):
    """Monthly MIS interest on deposit p."""
    return p * R / 1200


def need(m):
    """Deposit needed for m a month, rounded up to the next ₹1,000."""
    return math.ceil(round(m * 1200 / R, 2) / 1000) * 1000


def sc_q(p):
    """Quarterly SCSS interest on deposit p."""
    return p * SC / 400


DEPOSITS = (100000, 200000, 300000, 500000, 700000, 900000, 1000000, 1200000, 1500000)
GOALS = (2000, 3000, 5000, 8000, 9250)


def goal_js(lang, T):
    """Small 'deposit needed for this monthly income' tool. T: dict of labels (out, single, joint, over)."""
    import json
    return f'''                    <script>
                    (function(){{var R={R},T={json.dumps(T, ensure_ascii=False)},i=document.getElementById('misGoal'),o=document.getElementById('misGoalOut'),n=document.getElementById('misGoalNote'),t;
                    function f(x){{return '₹'+Math.round(x).toLocaleString('en-IN')}}
                    function u(){{var m=+i.value||0,d=Math.ceil(Math.round(m*1200/R)/1000)*1000;o.innerHTML=T.out+' <b>'+f(d)+'</b>';
                    n.textContent=d<=900000?T.single:d<=1500000?T.joint:T.over;
                    clearTimeout(t);t=setTimeout(function(){{if(window.gtag)gtag('event','mis_goal_calc',{{monthly:m,lang:'{lang}'}})}},1500)}}
                    if(i){{i.addEventListener('input',u);u()}}}})();
                    </script>
'''


# --- keep the older hand-written figures on the hi/bn MIS pages in step with the live rates ---
RD = _rate('post-office-rd-calculator.html', r'Current rate: <b>([\d.]+)%')


def rd_value(p, r=None, n=60):
    """Post Office RD maturity, same method as the RD page's calculator (each instalment compounds quarterly)."""
    r = RD if r is None else r
    return sum(p * (1 + r / 400) ** (4 * (n - k + 1) / 12) for k in range(1, n + 1))


# Figures the page text was first written with (MIS 7.4%, Oct–Dec 2026). live() swaps each for today's value,
# so a rate change only needs the English rate-check lines updated and the pages rebuilt.
_BASE = {'7.4%': lambda: pct(R),
         '₹5,550': lambda: inr(mo(900000)), '₹66,600': lambda: inr(mo(900000) * 12), '₹3,33,000': lambda: inr(mo(900000) * 60),
         '₹9,250': lambda: inr(mo(1500000)), '₹1,11,000': lambda: inr(mo(1500000) * 12),
         '₹3,96,080': lambda: inr(rd_value(round(mo(900000))))}
_BASE_Q = {'hi': ('अक्टूबर–दिसंबर 2026', 'अक्टू–दिस 2026'), 'bn': ('অক্টোবর–ডিসেম্বর 2026', 'অক্টো–ডিসে 2026')}


def live(s, lang):
    if not isinstance(s, str):
        return s
    for old, f in _BASE.items():
        s = s.replace(old, f())
    full, short = _BASE_Q[lang]
    q = quarter(lang)
    s = s.replace(full, q)
    if q != full:  # the glance tile uses a short form; once the quarter changes, show the full month names
        s = s.replace(short, q)
    return s
