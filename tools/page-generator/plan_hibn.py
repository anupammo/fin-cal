"""Shared figures, helpers and calculator tweaks for the Hindi and Bengali home loan, retirement, GST (rc_plan.py) and
compound interest, simple interest, inflation (rc_invest.py) pages, built to the level of the English pages that
loan_deep.py, misc_deep.py and interest_deep.py upgraded.

Every table figure comes from the English scripts' Python copies of the calculators' own maths, so the hi/bn tables
show the same numbers as the English pages:
  Home loan   loan_deep.emi / schedule (EMI stays the same, prepayment comes off the balance)   regional3 'homeloan'
  Retirement  misc_deep.retire (defaults read from the English page's inputs)                   regional3 'retirement'
  GST         misc_deep.gst_add / gst_remove                                                   regional3 'gst'
  Compound    interest_deep.comp   P x (1 + r/n)^(n x years)                                   regional2 'ci'
  Simple      interest_deep.simple P x r x years / 100                                         regional2 'si'
  Inflation   interest_deep.real   amount / (1 + i)^years; future cost amount x (1 + i)^years  regional2 'inflation'
Interest, inflation and return rates are examples or assumptions, never a bank's current rate.

The hi/bn calculators do not share the English calculator bugs that interest_deep.py fixed: the hi/bn compound interest
"quarterly" option already compounds 4 times a year, and the hi/bn inflation calculator already divides by (1 + i)^years.
Widget changes made here (regional2/regional3 are shared and untouched):
  * help texts that quoted current bank home loan rates or past inflation are replaced by neutral ones;
  * home loan opens at the English example (₹50 lakh) and hides the prepayment column of its schedule on phones;
  * retirement opens at the English defaults (₹50,000 a month, SIP step-up 10%) and says returns are assumptions.

Build:  cd tools/page-generator && NG_DATE=2026-12-31 python3 build_pages.py rc_plan rc_invest
then ./build_taxseason.sh twice and node scripts/migrate-page.mjs on the 12 pages (see README.md).
"""
import math, os, re

_cwd = os.getcwd()
import loan_deep as LD          # each import moves to the repo root; come back
import misc_deep as MD
import interest_deep as ID
os.chdir(_cwd)
from base import REPO

inr = ID.inr                    # ₹1,23,456
inr2 = lambda n: MD.inr(n, 2)   # ₹1,234.56
comp, simple, real, real_ret, fd_yield = ID.comp, ID.simple, ID.real, ID.real_ret, ID.fd_yield

UNITS = {'hi': ('लाख', 'करोड़', 'साल', 'महीने'), 'bn': ('লাখ', 'কোটি', 'বছর', 'মাস')}


def X(lang, hi, bn):
    return hi if lang == 'hi' else bn


def short(n, lang, d=2):
    lk, cr = UNITS[lang][:2]
    if n >= 1e7:
        return f'₹{n / 1e7:.{d}f} {cr}'
    if n >= 1e5:
        return f'₹{n / 1e5:.{d}f} {lk}'
    return inr(n)


def lakh(n, lang):
    return inr(n) if n < 1e5 else f'₹{n / 1e5:g} {UNITS[lang][0]}'


def yrs_mo(m, lang):
    y, mo = divmod(int(m), 12)
    u = UNITS[lang]
    out = ([f'{y} {u[2]}'] if y else []) + ([f'{mo} {u[3]}'] if mo else [])
    return ' '.join(out) or f'0 {u[3]}'


def pct(x, d=None):
    return f'{x:g}%' if d is None else f'{x:.{d}f}%'


def table(head, rows, hide=()):
    """Numbers right-aligned; any columns in `hide` are hidden on phones (keep at most 4 visible)."""
    def c(i):
        k = ('text-end' if i else '') + (' d-none d-sm-table-cell' if i in hide else '')
        return f' class="{k.strip()}"' if k.strip() else ''
    assert len(head) - len(hide) <= 4, head
    th = ''.join(f'<th{c(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td{c(i)}>{x}</td>' for i, x in enumerate(r)) + '</tr>' for r in rows)
    return f'''                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
'''


def small(t):
    return f'                    <p class="small text-muted">{t}</p>\n'


def lk(slug, text, lang):
    """Link to the page in this language if it exists, else the English page (or plain text if neither)."""
    if os.path.exists(os.path.join(REPO, lang, slug + '.html')):
        return f'<a href="/{lang}/{slug}">{text}</a>'
    if os.path.exists(os.path.join(REPO, slug + '.html')):
        return f'<a href="/{slug}">{text}</a>' + X(lang, ' (अंग्रेज़ी में)', ' (ইংরেজিতে)')
    return text


def india(lang, maths=False):
    """Bengali pages: one short line saying the rules and examples are Indian."""
    if lang != 'bn':
        return ''
    return small('এই পাতার উদাহরণ ভারতীয় টাকায় (₹) আর ভারতের ব্যাংক ও পোস্ট অফিসের নিয়ম ধরে; সুদের অঙ্কের সূত্র সব জায়গায় একই।' if maths
                 else 'এই পাতার নিয়ম, কর আর উদাহরণ ভারতের (ভারতীয় ব্যাংক, RBI আর আয়কর আইন অনুযায়ী)।')


# ---------------------------------------------------------------- widget tweaks
def set_default(form, id, v):
    """Change a field's starting value (number box and its slider)."""
    for fid in (id, id + 'R'):
        form, n = re.subn(rf'(id="{fid}"[^>]*?value=")[^"]*(")', rf'\g<1>{v}\2', form, count=1, flags=re.S)
        assert n, (fid, v)
    return form


def set_help(form, id, text):
    """Replace (or add) the help line under a field."""
    pat = rf'(<input type="range"[^>]*id="{id}R"[^>]*>)(\n            <div class="form-text">.*?</div>)?'
    form, n = re.subn(pat, lambda m: m.group(1) + f'\n            <div class="form-text">{text}</div>', form, count=1, flags=re.S)
    assert n, id
    return form


def tweak(d, defaults=(), helps=(), fn=None):
    form = d['form']
    for k, v in defaults:
        form = set_default(form, k, v)
    for k, t in helps:
        form = set_help(form, k, t)
    d['form'] = form
    if fn:
        fn(d)
    return d


def homeloan_phone(d):
    """The schedule has 5 columns; hide the prepayment column on phones (at most 4 visible)."""
    hc = ' d-none d-sm-table-cell'
    r = d['result']
    i = r.index('<tbody id="yearRows">')
    head = r[:i]
    ths = list(re.finditer(r'<th class="text-end">', head))
    assert len(ths) == 4, 'homeloan schedule head'
    k = ths[2].start()
    d['result'] = head[:k] + f'<th class="text-end{hc}">' + head[k + len('<th class="text-end">'):] + r[i:]
    old = 'bar(p, tInt); rows(out);'
    assert old in d['script']
    d['script'] = d['script'].replace(old, 'bar(p, tInt); NG.setHTML(\'yearRows\', out.map(function (r) { return \'<tr>\' + r.map(function (c, i) {'
                                      ' return \'<td\' + (i ? \' class="text-end\' + (i === 3 ? \'' + hc + '\' : \'\') + \'"\' : \'\') + \'>\' + c + \'</td>\'; }).join(\'\') + \'</tr>\'; }).join(\'\'));')


# ================================================================ home loan (loan_deep.py figures)
HP, HR, HY = LD.HP, LD.HR, LD.HY                       # ₹50 lakh, 8.5%, 20 years
H_EMI, H_ROWS, H_INT, H_Y1, H_HALF = LD.H_EMI, LD.H_ROWS, LD.H_INT, LD.H_Y1, LD.H_HALF
H_TEN = LD.H_TEN
H_E30, H_E20, H_E15 = LD.H_E30, LD.H_E20, LD.H_E15
H_B12 = LD.H_B12
H_M5K, H_I5K, H_ML, H_IL, H_ML10, H_IL10 = LD.H_M5K, LD.H_I5K, LD.H_ML, LD.H_IL, LD.H_ML10, LD.H_IL10
LIM24, LIM80C = LD.LIM24, LD.LIM80C
H_INCOMES = (50000, 75000, 100000, 150000, 200000)
loan_for_emi = LD.loan_for_emi


def h_rise(new):
    left = HY * 12 - 12
    e2 = LD.emi(H_B12, new, left)
    _, m2, i2 = LD.schedule(H_B12, new, 0, e=H_EMI)
    _, _, i_now = LD.schedule(H_B12, HR, 0, e=H_EMI)
    return new, e2, m2, i2 - i_now, left


H_RISE = [h_rise(HR + x) for x in (0.25, 0.5, 1.0)]
assert [round(r[1]) for r in H_RISE] == [round(r[4]) for r in LD.H_RISE] and [r[2] for r in H_RISE] == [r[5] for r in LD.H_RISE]

# ================================================================ retirement (misc_deep.py figures)
retire = MD.retire
R0, R40, R5, R7 = MD.R0, MD.r40, MD.r5, MD.r7
RA_AGE, RA_RET, RA_LIFE, RA_EXP, RA_INF, RA_PRE, RA_POST, RA_SAV, RA_STEP = MD.A, MD.RA, MD.LIFE, MD.EXP, MD.INF, MD.PRE, MD.POST, MD.SAV, MD.STEP

# ================================================================ GST (misc_deep.py figures)
GST_AMT, GST_RATES = MD.GST_AMT, MD.GST_RATES
gst_add, gst_remove = MD.gst_add, MD.gst_remove

# ================================================================ interest (interest_deep.py figures)
CI_P, CI_R, CI_YRS = ID.CI_P, ID.CI_R, ID.CI_YRS
SI_P, SI_RATES, SI_YRS = ID.SI_P, ID.SI_RATES, ID.SI_YRS
INF_R, INF_YRS = ID.INF_R, ID.INF_YRS


def double_years(r):
    return math.log(2) / math.log(1 + r / 100)
