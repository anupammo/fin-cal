# Budget day checklist (Union Budget 2027, expected 1 February 2027)

One article, three languages: `/budget-2027`, `/hi/budget-2027`, `/bn/budget-2027`
("Budget 2027: what changed for your income tax"). Code: `tools/page-generator/budget_2027_draft.py`
(page), `budget_wire.py` (cards, sitemap, URL list), `budget_day.sh` (one command).

## 1. Enter the announced values (only from official sources)

Edit `BUDGET_2027` in `tools/page-generator/budget_2027_draft.py`. Never enter a number from news
reports, social media or memory. Check each one against:

- **Budget speech** (Part B) on indiabudget.gov.in, and the **Finance Bill 2027** text (the law
  as proposed: section 115BAC slabs, 87A, 16(ia) standard deduction, the First Schedule rates and
  surcharge, 80C/80D/80CCD(1B), 24(b)). The Finance Bill wins where the speech is vague.
- **Income Tax Department** (incometaxindia.gov.in): its Budget pages, FAQs and tax calculator.
- **PIB** (pib.gov.in) press releases on the Budget's direct-tax proposals.

| Value | Where in `BUDGET_2027` |
| --- | --- |
| FY / AY the changes apply to (normally FY 2027-28 / AY 2028-29) | `fy`, `ay` |
| New regime slabs | `new.slabs` |
| Standard deduction (new / old) | `new.std_deduction`, `old.std_deduction` |
| 87A rebate: income limit and maximum (new / old) | `*.rebate_limit`, `*.rebate_max` |
| Old regime slabs and age exemptions | `old.slabs`, `old.exemption` |
| Cess | `cess` |
| Surcharge bands (new / old) | `surcharge` |
| 80C, 80D, 80CCD(1B), 24(b), professional tax | `limits` |
| Advance tax dates (one year on for FY 2027-28) | `advance` |

If the Budget is presented on another day, set `BUDGET_DATE` and run with `NG_DATE=<that day>`.

## 2. Check the drafts

    cd tools/page-generator && python3 budget_2027_draft.py

Open `drafts/budget-2027.html`, `drafts/hi/budget-2027.html`, `drafts/bn/budget-2027.html`. Every
changed rule is highlighted; check each row and the "tax on your salary" tables against the sources
above (the Income Tax Department calculator is a good cross-check for ₹12, 15 and 20 lakh).

## 3. Publish (one command)

    cd tools/page-generator && ./budget_day.sh --verify

It refuses while `BUDGET_2027` still equals today's rules. It writes the three pages, runs the whole
page pipeline three times (the third run must change nothing), adds the "What Budget 2027 changed"
card to the tax calculators hub and the income tax calculator (en/hi/bn), adds the three URLs to
`sitemap.xml`, `docs/url-map.txt`, `sitemap.html` and `src/llms.njk`, mirrors changed pages into
`src/`, and (with `--verify`) runs every check. Share images are made automatically by
`og_images.py` in the pipeline (`res/og/<lang>/budget-2027.jpg`). Safe to re-run after fixing a value.

Then: open the three pages on a phone-size window, read `git status` / `git diff`, commit, push.

## 4. Not on Budget day: switching the calculators (from 1 April 2027)

The calculators keep the FY 2026-27 rules until the new rules apply (normally 1 April 2027, once the
Finance Bill is passed; check for changes made while it was passed). Then copy the final values into
`tax_rules.CURRENT` and follow step 5 of the README in `budget_2027_draft.py` (`tax_apply.py` twice,
migrate the listed pages, fix the "old values still quoted" lines, bump the service-worker VERSION).
After the switch `budget_day.sh` refuses to regenerate the article, so its "before" column stays right.

## Left by hand

- Site search entry in `assets/js/theme.js` (optional).
- Taking the cards down later: `SHOW_CARDS = False` in `budget_wire.py`, then rebuild.
