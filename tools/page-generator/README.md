# Calculator page generator

Builds the calculator pages (income tax, GST, salary, EPF, HRA, gratuity, step-up SIP, CAGR,
home loan, retirement, XIRR, Post Office RD) from one Python file per page (`p_*.py`).

```bash
cd tools/page-generator
NG_DATE=2026-11-12 python3 build.py p_xirr        # writes ../../xirr-calculator.html
python3 inject_links.py && python3 inject_links_2.py   # menu + related links
python3 ../apply-theme.py && python3 fix_logo.py       # design system + logo
python3 ../pwa-head.py && python3 ../inject-hub-nav.py # PWA tags + Money Hub nav link
python3 inject_links_3.py && python3 inject_links_hi.py  # more related links + Hindi menu
python3 ../localize-chrome.py                           # Hindi/Bengali menus, footer and dates on hi/ and bn/ pages
python3 ../early-calc.py                               # run calculator scripts right after the calculator
python3 inject_links_r3.py                             # Loans & Tax menu + salary/tax cards on hi/bn home
python3 ../add-disclaimer.py                           # 'education only, not advice' line above every footer
```

### Hindi and Bengali pages

- `regional.py` holds the shared calculator widgets (form, results, maths) for the six small-savings
  calculators, with every label written separately in Hindi and Bengali, plus page helpers
  (`glance`, `note`, `table`, `make`).
- `p_<calc>_hi.py` / `p_<calc>_bn.py` (ppf, ssy, fd, rd, mis, scss) hold the hand-written article text
  and FAQs. They replace the old machine-translated pages at the same URLs under `/hi/` and `/bn/`.
- Write in everyday spoken language (Hindi with common English money words; colloquial Bengali),
  use 0-9 digits for amounts, and present worked examples as "suppose…", never as real customers.
- When small-savings rates change each quarter, update the rate defaults in `regional.py` and the
  figures in the page files, then rebuild.

- `base.py` holds the shared page shell (head, schema, nav, footer). It reuses the nav/footer of the
  original GST page from git commit `0c320d5`.
- Each `p_*.py` defines `PAGE` with: slug, title, description, h1, form, result, script, content, faqs.
- Give result elements ids that do not end in `R` next to a field id: sliders get the id `<field>R`.
- After building, check every number quoted in the article text against the calculator's output.
