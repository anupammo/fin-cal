# Calculator page generator

Builds the calculator pages (income tax, GST, salary, EPF, HRA, gratuity, step-up SIP, CAGR,
home loan, retirement, XIRR, Post Office RD) from one Python file per page (`p_*.py`).

```bash
cd tools/page-generator
NG_DATE=2026-11-12 python3 build.py p_xirr        # writes ../../xirr-calculator.html
python3 inject_links.py && python3 inject_links_2.py   # menu + related links
python3 ../apply-theme.py && python3 fix_logo.py       # design system + logo
python3 ../pwa-head.py && python3 ../inject-hub-nav.py # PWA tags + Money Hub nav link
python3 inject_links_3.py && python3 inject_links_4.py  # 80C planner + goal SIP calculator in the menus
python3 inject_links_hi.py                             # Hindi menu
python3 ../localize-chrome.py                           # Hindi/Bengali menus, footer and dates on hi/ and bn/ pages
python3 ../early-calc.py                               # run calculator scripts right after the calculator
python3 inject_links_r3.py                             # Loans & Tax menu + salary/tax cards on hi/bn home
python3 ../add-disclaimer.py                           # 'education only, not advice' line above every footer
python3 ../add-rate-check.py                           # 'current rate, last checked, source' line on small-savings pages (edit each quarter)
python3 ../fix-lang-menu.py                            # English/हिंदी/বাংলা menu points at the same page in that language
python3 ../hub-i18n/build.py                           # after adding hi/bn pages or hub strings: rebuild the hub's Hindi/Bengali wording
python3 inject_links_5.py                              # old vs new regime, rent receipt and advance tax pages in all menus/home pages
```

Tax-season pages (all three languages): `./build_taxseason.sh` rebuilds them from `p_taxseason.py` and runs the pipeline.
After rebuilding any page, mirror it into the Eleventy source with `node scripts/migrate-page.mjs <page.html>`.

### Income tax rules (one settings file)

`tax_rules.py` holds every income tax rule the site uses (FY label, both regimes' slabs, 87A rebate,
standard deduction, cess, surcharge, 80C/80D/80CCD(1B)/24(b) limits, advance-tax dates and shares).
After editing it, run `python3 tools/page-generator/tax_apply.py` from the repo root (run it twice: the
second run must change nothing). It rewrites `assets/js/tax-rules.js` (`window.NG_TAX`, loaded just before
`calc-core.js` on the income tax, old vs new regime, 80C and advance tax pages), the fallback copy inside
`calc-core.js` (used by salary, HRA, TDS and other pages that do not load tax-rules.js), the service-worker
pre-cache entry, and every `<!-- taxrules:NAME -->` block on those pages (slab tables, notes, examples,
break-even and advance-tax tables). `tax_blocks.py` renders the blocks; `base.page()` fills them too, so
regenerating a page keeps them current. Run `tax_apply.py` again after any regeneration or pipeline run,
then `node scripts/migrate-page.mjs` on the pages it lists, and fix the lines it reports as still quoting
an old value (FAQs and their JSON-LD, form labels, worked examples outside the blocks).
`budget_2027_draft.py` is the unpublished "Budget 2027: what changed" page (English, Hindi, Bengali; drafts in
`drafts/`). On Budget day, after entering the announced values, `./budget_day.sh --verify` publishes and wires all three
(`budget_wire.py`, a no-op pipeline step until then). Checklist: `docs/BUDGET-DAY.md`; steps in the draft's header.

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

### Money Hub in Hindi and Bengali

The hub app is written once, in English. `assets/js/hub-i18n.js` swaps its text on `/hi/money-hub` and
`/bn/money-hub` using the wording in `tools/hub-i18n/strings_*.txt` (three lines per entry: English,
Hindi, Bengali; `~` lines are patterns, `=` lines are whole sentences with «bold» parts). After changing
the hub's English text, add the new wording there and run `python3 tools/hub-i18n/build.py`. To find
missing wording, open the page with `window.HubL = { debug: true }` set first and read `HubL.missing`.
