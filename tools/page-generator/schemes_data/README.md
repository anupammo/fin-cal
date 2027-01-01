# Government schemes data

One JSON file per scheme: `central/<slug>.json` for Government of India schemes, `states/<state-key>/<slug>.json`
for state/UT schemes (state keys are in `schemes_common.STATES`, for example `west-bengal`). Everything in the
government-schemes section is generated from these files: the guide pages, the hub, the finder, the menus, the sitemaps
and llms.txt. Binding principles are in `docs/SCHEMES-PLAN.md`.

## Pages and URLs

| Page | English | Hindi | Bengali |
|---|---|---|---|
| Scheme guide | `/<slug>-scheme-guide` | `/hi/<slug>-scheme-guide` | `/bn/<slug>-scheme-guide` |
| Hub | `/government-schemes` | `/hi/government-schemes` | `/bn/government-schemes` |
| Finder | `/scheme-finder` | `/hi/scheme-finder` | `/bn/scheme-finder` |

The URLs are flat, not `/schemes/<slug>`. Every pipeline step (apply-theme, pwa-head, menus, localize-chrome,
og_images, desc_overrides, the inject_links scripts) globs only `*.html`, `hi/*.html` and `bn/*.html`, and
`scripts/migrate-page.mjs` takes the language from the parent folder and the slug from the file name. A subfolder
would be missed by all of them. A bare `<slug>-scheme` clashes with the calculator slugs (…`-scheme-…-calculator`),
so the suffix is `-scheme-guide`. `schemes_validate.py` refuses a slug whose page would overwrite a page that is not a
scheme guide (scheme guides carry `data-ng-scheme=`).

## Languages: suffix fields

Each text field exists three times: `field` (English), `field_hi`, `field_bn`. Names are `name_en`, `name_hi` and
`name_bn`. Hindi and Bengali are written natively, not machine-translated. Digits are always ASCII (0-9), and the
validator rejects Devanagari (०-९) and Bengali (০-৯) digits. Amounts use ₹ and Indian grouping (₹1,50,000 or ₹1.5 lakh).

Text fields, required in all three languages:
`ministry`, `summary` (70–165 characters; used as the meta description), `benefits`, `eligibility`, `exclusions`,
`documents`, `status_check`, `helpline` (lists of strings), `how_to_apply` (`{"online": [...], "offline": [...]}`, at least
one step in total), `finder_note` (string, may be empty) and `faqs` (`[{"q": ..., "a": ...}]`; plain text, shown on the
page and in FAQPage JSON-LD).

## Other fields

| Field | Meaning |
|---|---|
| `slug` | Same as the file name, lower-case `a-z0-9-` |
| `level` | `central` or `state`; `state` is `null` for central schemes, else a state key |
| `category` | A key of `schemes_common.CATEGORIES` (e.g. `pension`, `social security`, `savings`) |
| `audience` | Keys of `schemes_common.AUDIENCES` (`all`, `women`, `girls`, `farmers`, `workers`, …) |
| `official_url` | The scheme's official website: https only, on the allowlist below |
| `apply_url` | The official online application page, or `null` if you apply at a branch/office |
| `run_by` | Optional. `"bank"` only for a bank-run scheme, which allows a public-sector bank domain |
| `finder` | `age_min`, `age_max` (null = no upper limit), `gender` (`any`/`female`/`male`/`transgender`), `occupation` (list of `schemes_common.OCCUPATIONS` keys or `["any"]`), `residence` (`any`/`rural`/`urban`), `states` (`["all"]` or state keys), optional `income_max` (rupees a year), optional `not_for_taxpayers` |
| `related_calculators` | Existing calculator slugs. The first one is "the scheme's calculator" and gets a "Scheme guide →" link |
| `related_schemes` | Other scheme slugs |
| `sources` | `[{"url", "title", "accessed": "YYYY-MM-DD"}]`, at least one, all official |
| `last_checked` | `YYYY-MM-DD`, not in the future. It is shown on the page, and a notice appears after 180 days |
| `confidence` | `verified`, `partly verified` or `unverified` (shown on the page) |
| `notes` | Internal notes for editors. They are never rendered |

## Official-link allowlist (schemes_validate.py)

Every `official_url`, `apply_url` and source must use https and be on one of these (exact host or a subdomain; lookalikes fail):
`*.gov.in`, `*.nic.in` (includes myscheme.gov.in, india.gov.in, indiapost.gov.in), plus `pfrda.org.in`,
`npscra.nsdl.co.in`, `rbi.org.in`, `licindia.in`, `nabard.org`, `sidbi.in`, `mudra.org.in`, `standupmitra.in`.
Public-sector bank domains are allowed only when `"run_by": "bank"`. To add a host, edit `OFFICIAL_HOSTS` in
`schemes_validate.py`, and only for a body the Government runs or regulates.

## Adding a scheme

1. Copy a file in `central/` to `central/<new-slug>.json` (or `states/<state>/<new-slug>.json`). Fill every field in
   all three languages from the official source only, and set `sources`, `last_checked` and `confidence`.
   Never invent a helpline number; write "not listed here yet" until it is checked.
2. `cd tools/page-generator && python3 schemes_validate.py`, and fix every error (warnings are advisory).
3. Run `./build_taxseason.sh` twice; the second run must change nothing. It validates, generates (`p_schemes.py`),
   wires (`schemes_wire.py`: menus, sitemap.xml, sitemap.html, docs/url-map.txt, src/llms.njk) and draws share images.
4. Mirror the pages into Eleventy: `node scripts/migrate-page.mjs <new and changed .html files>`.
5. `npm run check` (then `git checkout -- css/bootstrap-purged.min.css`), `node scripts/verify-migration.mjs`,
   `python3 tools/sync-faq-schema.py`, then `git add -N` the new files and `scripts/build-pages.sh _x && python3 scripts/check-pages.py _x; rm -rf _x`.

No other file needs editing: the hub, finder, filters, menus and sitemaps pick the scheme up automatically. A new
`category` or `audience` key must first be added to `schemes_common.py`, with its en/hi/bn labels.
