"""Renders tax-rule text from tax_rules.CURRENT (or any rules dict of the same shape).

Used by tax_apply.py (pages, assets/js/tax-rules.js, calc-core.js fallback), by base.page() for the
page generators, and by budget_2027_draft.py. Nothing here holds a rule value of its own.

- compute_tax(rules, regime, **opts): Python copy of NG.computeTax in calc-core.js (same float maths,
  same rounding), so tables printed on pages match what the calculators show.
- render(name, lang, rules): HTML of the block between <!-- taxrules:NAME --> markers.
- apply(html, lang, rules): refreshes every marker block in a page (idempotent).
- js_rules(rules): the window.NG_TAX object.
"""
import datetime, json, math, re

import tax_rules

INF = float('inf')


# ---------- numbers ----------

def js_round(x):
    """Math.round: halves go up."""
    return math.floor(x + 0.5)


def inr(v, space=False):
    """Indian digit grouping: 1250000 -> ₹12,50,000."""
    n = int(js_round(v))
    neg, s = n < 0, str(abs(n))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ','.join(parts) + ',' + tail
    return ('-' if neg else '') + ('₹ ' if space else '₹') + s


def num(x):
    """12.0 -> '12', 12.75 -> '12.75', 1.5 -> '1.5'."""
    return ('%.2f' % x).rstrip('0').rstrip('.')


LAKH = {'en': 'lakh', 'hi': 'लाख', 'bn': 'লাখ'}
CRORE = {'en': 'crore', 'hi': 'करोड़', 'bn': 'কোটি'}


def lakh(v, lang='en'):
    """1200000 -> '₹12 lakh'; 10000000 and up -> '₹1 crore'."""
    if v >= 10000000:
        return f'₹{num(v / 1e7)} {CRORE[lang]}'
    return f'₹{num(v / 1e5)} {LAKH[lang]}'


def pct(r):
    return num(r * 100) + '%'


# ---------- the calculator (mirror of calc-core.js) ----------

def _slabs(pairs):
    return [(INF if u is None else u, r) for u, r in pairs]


def new_slabs(rules):
    return _slabs(rules['new']['slabs'])


def old_slabs(rules, age='normal'):
    exempt = rules['old']['exemption'][age]
    return [(exempt, 0.0)] + [(u, r) for u, r in _slabs(rules['old']['slabs']) if u > exempt]


def slab_tax(income, slabs):
    tax, lower, rows = 0.0, 0, []
    for upper, rate in slabs:
        if income > lower:
            part = min(income, upper) - lower
            t = part * rate
            rows.append(dict(frm=lower, to=upper, rate=rate, amount=part, tax=t))
            tax += t
        lower = upper
    return tax, rows


def _surcharge(rules, income, tax, regime, base_tax):
    col = 1 if regime == 'new' else 2
    rate = threshold = prev = 0
    for band in rules['surcharge']:
        if income > band[0]:
            prev, rate, threshold = rate, band[col], band[0]
    if not rate:
        return 0
    sc = tax * rate
    limit = base_tax(threshold) * (1 + prev) + (income - threshold)
    if tax + sc > limit:
        sc = max(0, limit - tax)
    return sc


def compute_tax(rules, regime, gross=0, other=0, salaried=True, age='normal', ded80C=0, ded80D=0, hra=0,
                homeLoan=0, nps1B=0, otherDed=0, employerNps=0, profTax=0):
    lim = rules['limits']
    total_in = gross + other
    if regime == 'new':
        std = min(rules['new']['std_deduction'], gross) if salaried else 0
        ded = employerNps
        slabs = new_slabs(rules)
    else:
        std = min(rules['old']['std_deduction'], gross) if salaried else 0
        ded = (min(ded80C, lim['c80']) + ded80D + hra + min(homeLoan, lim['home_loan']) + min(nps1B, lim['ccd1b'])
               + otherDed + employerNps + min(profTax, lim['prof_tax']))
        slabs = old_slabs(rules, age)
    taxable = max(0, total_in - std - ded)
    R = rules[regime]

    def after_rebate(inc):
        t = slab_tax(inc, slabs)[0]
        if inc <= R['rebate_limit']:
            return max(0, t - R['rebate_max'])
        if R.get('marginal_relief'):
            return min(t, inc - R['rebate_limit'])
        return t

    st, rows = slab_tax(taxable, slabs)
    tax = after_rebate(taxable)
    sc = _surcharge(rules, taxable, tax, regime, after_rebate)
    cess = (tax + sc) * rules['cess']
    return dict(taxable=taxable, slab_tax=st, rows=rows, rebate=st - tax, tax=tax, surcharge=sc, cess=cess,
                total=js_round(tax + sc + cess), std=std, deductions=ded)


def break_even(rules, gross, other=0, salaried=True, age='normal', exact=False):
    """Same bisection as the old vs new regime page: old-regime deductions that match the new-regime tax.

    The page's calculator rounds the bisection result up to the next ₹1,000, which overshoots by ₹1,000
    when the true break-even is a round number (₹4,50,000 shows as ₹4,51,000). exact=True steps back
    to the smallest multiple of ₹1,000 that really matches, as the printed tables do."""
    n = compute_tax(rules, 'new', gross=gross, other=other, salaried=salaried, age=age)['total']
    old = lambda d: compute_tax(rules, 'old', gross=gross, other=other, salaried=salaried, age=age, otherDed=d)['total']
    lo, hi = 0, gross + other
    if old(hi) > n:
        return n, None
    for _ in range(50):
        m = (lo + hi) / 2
        if old(m) <= n:
            hi = m
        else:
            lo = m
    d = math.ceil(hi / 1000) * 1000
    if exact and d >= 1000 and old(d - 1000) <= n:
        d -= 1000
    return n, d


BE_SALARIES = [800000, 1000000, 1275000, 1500000, 1800000, 2000000, 2500000, 3000000]


# ---------- dates ----------

MONTHS = {
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    'hi': ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'],
    'bn': ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর'],
}


def date_text(iso, lang):
    d = datetime.date.fromisoformat(iso)
    return f'{d.day} {MONTHS[lang][d.month - 1]} {d.year}'


# ---------- window.NG_TAX ----------

def js_rules(rules):
    a = rules['advance']
    lim = rules['limits']
    return {
        'fy': rules['fy'], 'ay': rules['ay'],
        'newSlabs': [list(s) for s in rules['new']['slabs']],
        'oldSlabs': [list(s) for s in rules['old']['slabs']],
        'oldExempt': dict(rules['old']['exemption']),
        'std': {'new': rules['new']['std_deduction'], 'old': rules['old']['std_deduction']},
        'rebate': {'new': {'limit': rules['new']['rebate_limit'], 'max': rules['new']['rebate_max'],
                           'marginal': bool(rules['new'].get('marginal_relief'))},
                   'old': {'limit': rules['old']['rebate_limit'], 'max': rules['old']['rebate_max'],
                           'marginal': bool(rules['old'].get('marginal_relief'))}},
        'cess': rules['cess'],
        'surcharge': [list(b) for b in rules['surcharge']],
        'limits': {'c80': lim['c80'], 'ccd1b': lim['ccd1b'], 'd80Self': lim['d80_self'],
                   'd80SelfSenior': lim['d80_self_senior'], 'd80Parents': lim['d80_parents'],
                   'd80ParentsSenior': lim['d80_parents_senior'], 'homeLoan': lim['home_loan'],
                   'profTax': lim['prof_tax']},
        'advance': {'due': list(a['due']), 'pct': list(a['pct']), 'safe': list(a['safe']), 'months': list(a['months']),
                    'presumptive': list(a['presumptive']), 'threshold': a['threshold'], 'interest': a['interest'],
                    'fyEnd': a['fy_end'],
                    'labels': {lang: [date_text(d, lang) for d in a['due']] for lang in ('en', 'hi', 'bn')}},
    }


def js_literal(rules):
    """Compact, stable JSON for embedding in JS (null = no upper limit)."""
    return json.dumps(js_rules(rules), ensure_ascii=False, separators=(',', ':'), sort_keys=False)


# ---------- HTML blocks ----------

ROW_IND = ' ' * 28
P_IND = ' ' * 20
CONT = ' ' * 24


def wrap(html, first=P_IND, cont=CONT, width=118):
    """Break a long line of HTML at spaces (never inside a tag), like the hand-written pages."""
    tokens, buf = [], ''
    for w in html.split(' '):
        buf = w if buf == '' else buf + ' ' + w
        if buf.count('<') == buf.count('>'):
            tokens.append(buf)
            buf = ''
    if buf:
        tokens.append(buf)
    lines, cur = [], first + tokens[0]
    for t in tokens[1:]:
        if len(cur) + 1 + len(t) > width:
            lines.append(cur)
            cur = cont + t
        else:
            cur += ' ' + t
    lines.append(cur)
    return '\n'.join(lines)


T = {
    'upto': {'en': 'Up to {a}', 'hi': '{a} तक', 'bn': '{a} পর্যন্ত'},
    'above': {'en': 'Above {a}', 'hi': '{a} से अधिक', 'bn': '{a}-এর বেশি'},
    'nil': {'en': 'Nil', 'hi': 'शून्य', 'bn': 'শূন্য'},
    'first_pct': {'en': '{p} of the tax', 'hi': 'टैक्स का {p}', 'bn': 'করের {p}'},
    'one_go': {'en': '{p} in one go', 'hi': 'पूरा {p} एक बार में', 'bn': 'পুরো {p} একবারে'},
}


def _band_label(lo, hi, lang):
    if lo == 0:
        return T['upto'][lang].format(a=inr(hi))
    if hi == INF:
        return T['above'][lang].format(a=inr(lo))
    return f'{inr(lo + 1)} – {inr(hi)}'


def _rate(r, lang):
    return T['nil'][lang] if r == 0 else pct(r)


def new_slab_rows(rules, lang):
    rows, lo = [], 0
    for hi, r in new_slabs(rules):
        rows.append(f'{ROW_IND}<tr><td>{_band_label(lo, hi, lang)}</td><td>{_rate(r, lang)}</td></tr>')
        lo = hi
    return '\n'.join(rows)


def _rate_at(slabs, x):
    lo = 0
    for hi, r in slabs:
        if lo <= x < hi:
            return r
        lo = hi
    return slabs[-1][1]


def old_slab_rows(rules, lang):
    ages = ('normal', 'senior', 'super')
    tables = {a: old_slabs(rules, a) for a in ages}
    cuts = sorted({u for a in ages for u, _ in tables[a] if u != INF})
    rows, lo = [], 0
    for hi in cuts + [INF]:
        probe = lo + 0.5
        cells = ''.join(f'<td>{_rate(_rate_at(tables[a], probe), lang)}</td>' for a in ages)
        rows.append(f'{ROW_IND}<tr><td>{_band_label(lo, hi, lang)}</td>{cells}</tr>')
        lo = hi
    return '\n'.join(rows)


def advance_rows(rules, lang):
    a = rules['advance']
    rows, last = [], len(a['due']) - 1
    for i, (d, p) in enumerate(zip(a['due'], a['pct'])):
        dt = date_text(d, lang)
        first = T['first_pct'][lang].format(p=pct(p)) if i == 0 else pct(p)
        pres = T['one_go'][lang].format(p=pct(a['presumptive'][i])) if a['presumptive'][i] else '–'
        if i == last:
            dt = f'<b>{dt}</b>'
        rows.append(f'{ROW_IND}<tr><td>{dt}</td><td>{first}</td><td>{pres}</td></tr>')
    return '\n'.join(rows)


def be_table_line(rules, lang):
    cells = []
    for g in BE_SALARIES:
        n, d = break_even(rules, g, exact=True)
        cells.append(f'<tr><td>{lakh(g, lang)}</td><td>{inr(n)}</td><td>{inr(d) if d is not None else "–"}</td></tr>')
    return ' ' * 24 + '<tbody>' + ''.join(cells) + '</tbody>'


def _ul(items, ind=P_IND):
    return '\n'.join([ind + '<ul>'] + [wrap(f'<li>{i}</li>', ind + '    ', ind + '        ') for i in items] + [ind + '</ul>'])


def new_notes(rules):
    N = rules['new']
    lim = N['rebate_limit']
    probe = lim + 10000
    st = slab_tax(probe, new_slabs(rules))[0]
    return _ul([
        f'<b>Standard deduction:</b> {inr(N["std_deduction"])} for salaried employees and pensioners.',
        f'<b>Rebate (Section 87A):</b> up to {inr(N["rebate_max"])}, so there is <b>no tax if taxable income is up '
        f'to {lakh(lim)}</b>. For salaried people that means zero tax on a salary up to {lakh(lim + N["std_deduction"])}.',
        f'<b>Marginal relief:</b> if your taxable income is just above {lakh(lim)}, your tax cannot be '
        f'more than the income above {lakh(lim)}. Example: on ₹{probe / 1e5:.2f} lakh the slab tax is {inr(st)}, but '
        f'you pay only {inr(probe - lim)} + cess.',
        'The new regime is the <b>default</b>. Most deductions (80C, 80D, HRA, home-loan interest on '
        'a self-occupied house) are not allowed; employer NPS contribution under 80CCD(2) is.'])


def old_notes(rules):
    O, lim = rules['old'], rules['limits']
    return wrap(f'<p>Under the old regime the standard deduction is {inr(O["std_deduction"])} and the 87A rebate is '
                f'{inr(O["rebate_max"])}, so there is no tax up to {lakh(O["rebate_limit"])} of taxable income. In exchange '
                f'you can claim deductions such as 80C ({lakh(lim["c80"])}), 80D, HRA, home-loan interest '
                f'({lakh(lim["home_loan"])}), NPS 80CCD(1B) ({inr(lim["ccd1b"])}) and more.</p>')


def surcharge_text(rules):
    same = [f'{pct(n)} above {lakh(t)}' for t, n, o in rules['surcharge'] if n == o]
    diff = []
    prev_new = 0
    for t, n, o in rules['surcharge']:
        if n != o:
            note = f'the new regime caps it at {pct(n)}' if n == prev_new else f'{pct(n)} in the new regime'
            diff.append(f'{pct(o)} above {lakh(t)} ({note})')
        prev_new = n
    s = ', '.join(same)
    if diff:
        s += ', and in the old regime ' + ', '.join(diff)
    return wrap(f'<p>A surcharge applies on high incomes: {s}. Marginal relief on surcharge is applied automatically. '
                f'A {pct(rules["cess"])} health and education cess is then added on tax plus surcharge.</p>')


def _short_l(v):
    return num(v / 1e5)


def example_15l(rules):
    g = 1500000
    n = compute_tax(rules, 'new', gross=g)
    parts = []
    for r in n['rows']:
        if r['tax'] <= 0:
            continue
        top = r['frm'] + r['amount']
        label = (f'{_short_l(r["frm"])}–{_short_l(top)}L' if top == r['to']
                 else f'{_short_l(r["frm"])}–{_short_l(top)}L at {pct(r["rate"])}')
        parts.append(f'{inr(r["tax"])} ({label})')
    c80, d80 = rules['limits']['c80'], 25000
    o = compute_tax(rules, 'old', gross=g, ded80C=c80, ded80D=d80)
    oparts = ' + '.join(inr(r['tax']) for r in o['rows'] if r['tax'] > 0)
    diff = o['total'] - n['total']
    if diff >= 100000:
        verdict = f'The new regime saves over {lakh(math.floor(diff / 1e5) * 1e5)} here.'
    elif diff > 0:
        verdict = f'The new regime saves about {inr(diff)} here.'
    else:
        verdict = f'The old regime saves about {inr(-diff)} here.'
    p1 = (f'<p><b>New regime:</b> {inr(g)} − {inr(n["std"])} standard deduction = {inr(n["taxable"])} taxable. Tax = '
          f'{" + ".join(parts)} = {inr(n["slab_tax"] - n["rebate"])}, plus {pct(rules["cess"])} cess = <b>{inr(n["total"])}</b>.</p>')
    p2 = (f'<p><b>Old regime</b> with {lakh(c80)} 80C and {inr(d80)} 80D: {inr(g)} − {inr(o["std"])} − {inr(o["deductions"])} = '
          f'{inr(o["taxable"])} taxable. Tax = {oparts} = {inr(o["tax"])}, plus cess = <b>{inr(o["total"])}</b>. '
          f'{verdict} The old regime usually wins only when you have large HRA and home-loan deductions.</p>')
    return wrap(p1) + '\n' + wrap(p2)


def be_tip(rules):
    a = break_even(rules, 1500000, exact=True)[1]
    b = break_even(rules, 2000000, exact=True)[1]
    show = lambda d: lakh(round(d / 1e5, 1) * 1e5) if d is not None else 'n/a'
    zero = rules['new']['rebate_limit'] + rules['new']['std_deduction']
    return wrap(f'<li>Break-even deductions (beyond the standard deduction) for a salaried person below 60: about '
                f'<b>{show(a)} at ₹15 lakh salary and {show(b)} at ₹20 lakh</b>. If your deductions are lower than this, '
                f'the new regime is cheaper. Up to {lakh(zero)} salary the new regime is always better because the tax is zero.</li>',
                ' ' * 24, ' ' * 28)


def be_note(rules):
    return wrap(f'<p class="small">Salaried, standard deduction included ({inr(rules["new"]["std_deduction"])} new, '
                f'{inr(rules["old"]["std_deduction"])} old), {pct(rules["cess"])} cess, no other income. "Deductions" means '
                f'everything you subtract in the old regime besides the standard deduction.</p>')


def deduction_list(rules):
    lim = rules['limits']
    par = (f'{inr(lim["d80_parents"])}–{inr(lim["d80_parents_senior"])}' if lim['d80_parents'] != lim['d80_parents_senior']
           else inr(lim['d80_parents']))
    return _ul([
        f'Section 80C: up to {inr(lim["c80"])} (EPF often fills much of it on its own)',
        f'Section 80D: {inr(lim["d80_self"])} for your family, plus {par} for parents',
        f'NPS 80CCD(1B): {inr(lim["ccd1b"])}',
        f'Home-loan interest, Section 24(b): up to {inr(lim["home_loan"])} on a self-occupied home',
        'HRA exemption: depends on rent and salary (use the <a href="hra-calculator">HRA calculator</a>)'])


def other_deductions(rules):
    lim = rules['limits']
    return _ul([
        f'<b>NPS – 80CCD(1B):</b> an extra {inr(lim["ccd1b"])} for your own NPS contribution, over and above 80C.',
        f'<b>Health insurance – 80D:</b> up to {inr(lim["d80_self"])} for yourself, spouse and children '
        f'({inr(lim["d80_self_senior"])} if you are 60+), plus up to {inr(lim["d80_parents"])} for parents '
        f'({inr(lim["d80_parents_senior"])} if they are 60+). Preventive health check-ups of up to ₹5,000 count within these limits.',
        '<b>Employer NPS – 80CCD(2):</b> allowed in both regimes.',
        '<b>HRA and home-loan interest (24(b)):</b> old regime only.'])


# name -> (languages it exists in, renderer(rules, lang))
BLOCKS = {
    'new-slabs': (('en', 'hi', 'bn'), new_slab_rows),
    'old-slabs': (('en', 'hi', 'bn'), old_slab_rows),
    'advance-schedule': (('en', 'hi', 'bn'), advance_rows),
    'be-table': (('en', 'hi', 'bn'), be_table_line),
    'new-notes': (('en',), lambda r, l: new_notes(r)),
    'old-notes': (('en',), lambda r, l: old_notes(r)),
    'surcharge': (('en',), lambda r, l: surcharge_text(r)),
    'example-15l': (('en',), lambda r, l: example_15l(r)),
    'be-tip': (('en',), lambda r, l: be_tip(r)),
    'be-note': (('en',), lambda r, l: be_note(r)),
    'deduction-list': (('en',), lambda r, l: deduction_list(r)),
    'other-deductions': (('en',), lambda r, l: other_deductions(r)),
}


def render(name, lang, rules=None):
    langs, fn = BLOCKS[name]
    if lang not in langs:
        raise KeyError(f'block {name} has no {lang} version')
    return fn(rules or tax_rules.CURRENT, lang)


MARKER = re.compile(r'(?P<ind>[ \t]*)<!-- taxrules:(?P<name>[\w-]+) -->\n(?P<body>.*?)\n(?P=ind)<!-- /taxrules:(?P=name) -->', re.S)


def marked(name, lang, rules=None, ind=P_IND):
    return f'{ind}<!-- taxrules:{name} -->\n{render(name, lang, rules)}\n{ind}<!-- /taxrules:{name} -->'


def apply(html, lang, rules=None):
    """Re-render every marker block in html. Unknown block names raise, so typos are caught."""
    return MARKER.sub(lambda m: f'{m["ind"]}<!-- taxrules:{m["name"]} -->\n{render(m["name"], lang, rules)}\n'
                                f'{m["ind"]}<!-- /taxrules:{m["name"]} -->', html)


def strip_blocks(html):
    """html with marker blocks emptied (for finding stale values outside them)."""
    return MARKER.sub(lambda m: '\n' * m.group(0).count('\n'), html)
