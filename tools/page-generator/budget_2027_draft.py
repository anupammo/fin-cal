#!/usr/bin/env python3
"""DRAFT page: "Budget 2027: what changed for your income tax" (English). NOT PUBLISHED.

    cd tools/page-generator && python3 budget_2027_draft.py            # writes drafts/budget-2027.html only
    cd tools/page-generator && python3 budget_2027_draft.py --publish  # Budget day: writes ../../budget-2027.html

The page compares two rule sets of the same shape:
  BEFORE      = tax_rules.CURRENT  (FY 2026-27, what every calculator uses today)
  BUDGET_2027 = the rules announced on 1 February 2027. Until then it is a copy of CURRENT, so the
                draft shows "no change" everywhere. Never fill it with guessed numbers.

README: Budget-day steps (1 February 2027)
------------------------------------------
 1. Edit BUDGET_2027 below with the announced values (slabs, std deduction, 87A rebate limit and
    maximum, cess, surcharge bands, 80C/80D/80CCD(1B)/24(b) limits). Set 'fy' to '2027-28' and 'ay' to
    '2028-29' and move the 'advance' dates one year on if the changes are for FY 2027-28.
 2. Check the draft: python3 budget_2027_draft.py, open drafts/budget-2027.html and check every
    number against the Budget speech / Finance Bill. The script refuses --publish while BUDGET_2027
    still equals CURRENT.
 3. Publish the article (BEFORE still = FY 2026-27 rules, so the "before" column is right):
       NG_DATE=2027-02-01 python3 budget_2027_draft.py --publish        # writes ../../budget-2027.html
    then run the page pipeline for menus, theme, logo, PWA tags (the post-generator lines of
    build_taxseason.sh: inject_links*.py, ../apply-theme.py, fix_logo.py, ../pwa-head.py ... dedupe_pipeline.py),
    and mirror it: node scripts/migrate-page.mjs budget-2027.html
 4. Add the URL: append /budget-2027 to docs/url-map.txt and a <url> entry for
    https://nivesguru.in/budget-2027 to sitemap.xml (and link it from tax-calculators.html if wanted).
 5. Switch the calculators to the new rules when they apply (normally from 1 April 2027, FY 2027-28;
    until then FY 2026-27 users still need the old rules): copy BUDGET_2027's values into
    tax_rules.CURRENT, then from the repo root
       python3 tools/page-generator/tax_apply.py        # tax-rules.js, calc-core.js fallback, pages, service worker
       python3 tools/page-generator/tax_apply.py        # second run must report 0 files changed
       node scripts/migrate-page.mjs <pages it lists>
    and fix by hand every line it lists under "Old values still quoted" (FAQs, examples, form labels,
    the FAQ JSON-LD in <head>, FY labels in titles). Bump VERSION in serviceWorker.js.
    After that, BEFORE = the new rules: re-running --publish would show "no change", so do not
    regenerate budget-2027.html again (or first save the FY 2026-27 dict and point BEFORE at it).
 6. Verify: npm run check (ALL CLEAN), node scripts/verify-migration.mjs (0 failed), open the tax
    calculators at ₹7, 12, 12.75, 20 and 50 lakh in both regimes, and
       scripts/build-pages.sh _x && python3 scripts/check-pages.py _x && rm -rf _x
"""
import copy, os, sys

os.environ.setdefault('NG_DATE', '2027-02-01')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base  # noqa: E402
import tax_rules  # noqa: E402
import tax_blocks as B  # noqa: E402

BEFORE = tax_rules.CURRENT

# Placeholder: identical to CURRENT until the Budget is presented. Edit on Budget day (step 1).
BUDGET_2027 = copy.deepcopy(tax_rules.CURRENT)

SALARIES = [800000, 1200000, 1500000, 2000000, 3000000]
OLD_80D = 25000  # assumed health-insurance premium for the old-regime column (an example, not a limit)


def slabs_text(rules, regime):
    rows, lo = [], 0
    pairs = B.new_slabs(rules) if regime == 'new' else B.old_slabs(rules)
    for hi, r in pairs:
        band = (f'up to {B.lakh(hi)}' if lo == 0 else (f'above {B.lakh(lo)}' if hi == B.INF else f'{B.lakh(lo)}–{B.lakh(hi)}'))
        rows.append(f'{band}: {B.pct(r) if r else "nil"}')
        lo = hi
    return '; '.join(rows)


def surcharge_text(rules, col):
    return ', '.join(f'{B.pct(b[col])} above {B.lakh(b[0])}' for b in rules['surcharge'])


def items(rules):
    N, O, L = rules['new'], rules['old'], rules['limits']
    return [
        ('New regime slabs', slabs_text(rules, 'new')),
        ('New regime standard deduction', B.inr(N['std_deduction'])),
        ('New regime 87A rebate', f'up to {B.inr(N["rebate_max"])}; no tax up to {B.lakh(N["rebate_limit"])} of taxable income'),
        ('Zero-tax salary (new regime)', B.lakh(N['rebate_limit'] + N['std_deduction'])),
        ('Old regime slabs (below 60)', slabs_text(rules, 'old')),
        ('Old regime standard deduction', B.inr(O['std_deduction'])),
        ('Old regime 87A rebate', f'up to {B.inr(O["rebate_max"])}; no tax up to {B.lakh(O["rebate_limit"])}'),
        ('Health and education cess', B.pct(rules['cess'])),
        ('Surcharge, new regime', surcharge_text(rules, 1)),
        ('Surcharge, old regime', surcharge_text(rules, 2)),
        ('Section 80C', B.inr(L['c80'])),
        ('Section 80D (self / parents, below 60)', f'{B.inr(L["d80_self"])} / {B.inr(L["d80_parents"])}'),
        ('Section 80D (60+)', B.inr(L['d80_self_senior'])),
        ('NPS 80CCD(1B)', B.inr(L['ccd1b'])),
        ('Home-loan interest 24(b)', B.inr(L['home_loan'])),
        ('Advance tax instalments', ' · '.join(f'{B.pct(p)} by {B.date_text(d, "en")}' for d, p in
                                               zip(rules['advance']['due'], rules['advance']['pct']))),
    ]


def tax(rules, regime, g):
    if regime == 'new':
        return B.compute_tax(rules, 'new', gross=g)['total']
    return B.compute_tax(rules, 'old', gross=g, ded80C=rules['limits']['c80'], ded80D=OLD_80D)['total']


def change(a, b):
    d = b - a
    return 'no change' if d == 0 else (f'saves {B.inr(-d)}' if d < 0 else f'costs {B.inr(d)} more')


def content(before, after):
    fyb, fya = before['fy'], after['fy']
    same = before == after
    out = []
    out.append(f'''                    <h2>What changed</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>Rule</th><th>FY {fyb} (before)</th><th>After Budget 2027 (FY {fya})</th></tr></thead>
                        <tbody>''')
    for (k, a), (_, b) in zip(items(before), items(after)):
        mark = '' if a == b else ' class="table-warning"'
        out.append(f'                            <tr{mark}><td>{k}</td><td>{a}</td><td>{b if a != b else "No change"}</td></tr>')
    out.append('''                        </tbody>
                    </table></div>''')

    for regime, title, note in (
            ('new', 'New regime', 'Salaried, below 60, standard deduction only.'),
            ('old', 'Old regime', f'Salaried, below 60, standard deduction, full 80C and {B.inr(OLD_80D)} of 80D.')):
        out.append(f'''
                    <h2>Tax on your salary: {title.lower()}, before and after</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>Salary</th><th>FY {fyb}</th><th>After Budget 2027</th><th>Change</th></tr></thead>
                        <tbody>''')
        for g in SALARIES:
            a, b = tax(before, regime, g), tax(after, regime, g)
            out.append(f'                            <tr><td>{B.lakh(g)}</td><td>{B.inr(a)}</td><td>{B.inr(b)}</td><td>{change(a, b)}</td></tr>')
        out.append(f'''                        </tbody>
                    </table></div>
                    <p class="small">{note} Tax includes surcharge and {B.pct(after["cess"])} cess.</p>''')

    gains = []
    for g in SALARIES:
        for regime, name in (('new', 'new'), ('old', 'old')):
            d = tax(before, regime, g) - tax(after, regime, g)
            if d > 0:
                gains.append(f'<li>At {B.lakh(g)} in the {name} regime you pay {B.inr(d)} less a year ({B.inr(d / 12)} a month).</li>')
            elif d < 0:
                gains.append(f'<li>At {B.lakh(g)} in the {name} regime you pay {B.inr(-d)} more a year.</li>')
    be = []
    for g in (1500000, 2000000):
        a, b = B.break_even(before, g, exact=True)[1], B.break_even(after, g, exact=True)[1]
        if a != b:
            be.append(f'<li>At {B.lakh(g)} the old regime now needs {B.inr(b) if b else "n/a"} of deductions to match the new one '
                      f'(it was {B.inr(a) if a else "n/a"}).</li>')
    out.append('''
                    <h2>Who gains</h2>''')
    if gains or be:
        out.append('                    <ul>\n' + '\n'.join('                        ' + x for x in gains + be) + '\n                    </ul>')
    else:
        out.append('                    <p>Nothing changes for salaried people at these incomes: the slabs, rebate, standard '
                   'deduction and deduction limits are the same as before.</p>')
    out.append('''
                    <h2>Work out your own tax</h2>
                    <p><a href="income-tax-calculator">Income tax calculator</a> · <a href="old-vs-new-tax-regime-calculator">Old vs new regime calculator</a> ·
                        <a href="80c-tax-saving-calculator">80C tax-saving planner</a> · <a href="advance-tax-calculator">Advance tax calculator</a> ·
                        <a href="salary-calculator">In-hand salary calculator</a> · <a href="tds-calculator">TDS calculator</a></p>''')
    if same:
        out.insert(0, '                    <div class="alert alert-warning">DRAFT: the Budget 2027 values have not been '
                      'entered yet, so this page shows no changes.</div>')
    return '\n'.join(out) + '\n'


def build(before=BEFORE, after=BUDGET_2027):
    zero_b = before['new']['rebate_limit'] + before['new']['std_deduction']
    zero_a = after['new']['rebate_limit'] + after['new']['std_deduction']
    return dict(
        lang='en', slug='budget-2027', image='https://nivesguru.in/res/meta/income-tax-calculator.png',
        title='Budget 2027 Income Tax Changes: Old vs New Slabs, Tax on Your Salary | Nivesguru',
        description='What Budget 2027 changed for your income tax: slabs, 87A rebate, standard deduction and 80C/80D limits, '
                    'with tax on ₹8–30 lakh salaries before and after, in both regimes.',
        app_name='Budget 2027 income tax changes', h1='Budget 2027: what changed for your income tax',
        crumb='Budget 2027 income tax', tagline=f'FY {before["fy"]} vs Budget 2027 · new and old regime · tax on ₹8–30 lakh',
        basis=f'Before: {before["basis"]}. After: Budget 2027 as presented on 1 February 2027',
        app_html=f'''                        <div class="card shadow border-0"><div class="card-body p-4">
                            <p class="mb-1"><b>Zero-tax salary, new regime:</b> {B.lakh(zero_b)} → {B.lakh(zero_a)}</p>
                            <p class="mb-0"><b>Standard deduction:</b> {B.inr(before["new"]["std_deduction"])} → {B.inr(after["new"]["std_deduction"])}</p>
                        </div></div>''',
        content=content(before, after),
        faqs=[
            ('When do the Budget 2027 income tax changes apply?',
             'Changes to slabs, rebate and deductions normally apply from 1 April 2027, to income of FY 2027-28, once the '
             'Finance Bill is passed. Tax for FY 2026-27 (the year ending 31 March 2027) uses the earlier rules.'),
            ('Should I switch tax regime after the Budget?',
             'Compare both regimes with your own salary and deductions in the old vs new regime calculator. Salaried '
             'people can choose the regime every year.'),
        ])


if __name__ == '__main__':
    publish = '--publish' in sys.argv
    if publish and BUDGET_2027 == BEFORE:
        sys.exit('BUDGET_2027 still equals tax_rules.CURRENT: enter the Budget values before publishing.')
    p = build()
    out_dir = os.path.abspath(os.path.join(HERE, '..', '..')) if publish else os.path.join(HERE, 'drafts')
    os.makedirs(out_dir, exist_ok=True)
    saved = base.REPO
    base.REPO = out_dir          # base.page() writes {REPO}/{slug}.html
    try:
        base.page(p)
    finally:
        base.REPO = saved
    print('wrote', os.path.relpath(os.path.join(out_dir, p['slug'] + '.html')))
