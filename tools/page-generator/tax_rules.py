"""Single source of truth for the income tax rules used on nivesguru.in.

Every tax calculator and every slab table on the income tax, old vs new regime, 80C planner and
advance tax pages (English, Hindi, Bengali) is built from CURRENT. When a Budget changes the
rules, edit the values below and run

    python3 tools/page-generator/tax_apply.py

which rewrites assets/js/tax-rules.js (window.NG_TAX, read by the calculators), the fallback copy
inside calc-core.js (used by pages that do not load tax-rules.js, e.g. salary, HRA, TDS), the
service-worker pre-cache entry, and every block between <!-- taxrules:NAME --> markers on the
pages. It then lists any sentence outside the markers that still quotes an old value.

Amounts are in rupees, rates are fractions (0.05 = 5%). An upper limit of None means "and above".
Values are those the site used for FY 2026-27 on 30 December 2026 (Finance Act 2025 slabs,
unchanged by Budget 2026). Do not put guessed Budget numbers here: use budget_2027_draft.py.
"""

CURRENT = {
    'fy': '2026-27',              # financial year the rules apply to
    'ay': '2027-28',              # assessment year (advance tax challan)
    'basis': 'Finance Act 2025 slabs, unchanged for FY 2026-27',

    # New regime (section 115BAC, the default)
    'new': {
        'slabs': [(400000, 0.0), (800000, 0.05), (1200000, 0.10), (1600000, 0.15),
                  (2000000, 0.20), (2400000, 0.25), (None, 0.30)],
        'std_deduction': 75000,   # salaried and pensioners
        'rebate_limit': 1200000,  # section 87A: no tax if taxable income is up to this
        'rebate_max': 60000,      # largest 87A rebate
        'marginal_relief': True,  # tax just above the limit cannot exceed the income above it
    },

    # Old regime
    'old': {
        'slabs': [(250000, 0.0), (500000, 0.05), (1000000, 0.20), (None, 0.30)],
        # basic exemption by age; for 60+ and 80+ it replaces the lower slabs
        'exemption': {'normal': 250000, 'senior': 300000, 'super': 500000},
        'std_deduction': 50000,
        'rebate_limit': 500000,
        'rebate_max': 12500,
    },

    'cess': 0.04,                 # health and education cess on tax + surcharge

    # Surcharge on tax when taxable income exceeds the threshold: (threshold, new regime, old regime).
    # Marginal relief on surcharge is applied by the calculators.
    'surcharge': [(5000000, 0.10, 0.10), (10000000, 0.15, 0.15),
                  (20000000, 0.25, 0.25), (50000000, 0.25, 0.37)],

    # Deduction limits (old regime only, except where noted)
    'limits': {
        'c80': 150000,            # section 80C (EPF, PPF, ELSS, LIC, principal, fees...)
        'ccd1b': 50000,           # section 80CCD(1B), own NPS over and above 80C
        'd80_self': 25000,        # section 80D, self/spouse/children below 60
        'd80_self_senior': 50000, # section 80D, self 60+
        'd80_parents': 25000,     # section 80D, parents below 60
        'd80_parents_senior': 50000,
        'home_loan': 200000,      # section 24(b), self-occupied house
        'prof_tax': 2500,         # professional tax
    },

    # Advance tax (sections 208-211, interest 234B/234C)
    'advance': {
        'due': ['2026-06-15', '2026-09-15', '2026-12-15', '2027-03-15'],
        'pct': [0.15, 0.45, 0.75, 1.0],      # cumulative share of the year's tax due by each date
        'safe': [0.12, 0.36, 0.75, 1.0],     # no 234C interest if at least this much was paid
        'months': [3, 3, 3, 1],              # months of 234C interest for each shortfall
        'presumptive': [0, 0, 0, 1.0],       # 44AD / 44ADA: everything by the last date
        'threshold': 10000,                  # advance tax needed only if tax after TDS is at least this
        'interest': 0.01,                    # per month, 234B and 234C
        'fy_end': '2027-03-31',
    },
}
