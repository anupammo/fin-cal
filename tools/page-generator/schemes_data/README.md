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
| State hub | `/<state-key>-government-schemes` | `/hi/<state-key>-government-schemes` | `/bn/<state-key>-government-schemes` |
| Finder | `/scheme-finder` | `/hi/scheme-finder` | `/bn/scheme-finder` |

The finder takes `?state=<state-key>` (the state hubs and state scheme guides link to it): the state is preselected and the
matches are listed at once. An unknown value is ignored.

The URLs are flat, not `/schemes/<slug>`. Every pipeline step (apply-theme, pwa-head, menus, localize-chrome,
og_images, desc_overrides, the inject_links scripts) globs only `*.html`, `hi/*.html` and `bn/*.html`, and
`scripts/migrate-page.mjs` takes the language from the parent folder and the slug from the file name. A subfolder
would be missed by all of them. A bare `<slug>-scheme` clashes with the calculator slugs (…`-scheme-…-calculator`),
so the suffix is `-scheme-guide`. State hubs use `-government-schemes` for the same reason (no calculator or other page
ends with it, and it cannot collide with a `-scheme-guide`). `schemes_validate.py` refuses a slug whose page would
overwrite a page that is not a scheme guide (scheme guides carry `data-ng-scheme=`), and a state hub whose file exists
without the state-hub marker (`data-ng-state-hub=`).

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
| `level` | `central` or `state`; `state` is `null` for central schemes, else a state key. The folder must agree: `central/` holds only `central`, `states/<key>/` only `state` with `"state": "<key>"` |
| `category` | A key of `schemes_common.CATEGORIES` (e.g. `pension`, `social security`, `savings`) |
| `audience` | Keys of `schemes_common.AUDIENCES` (`all`, `women`, `girls`, `farmers`, `workers`, …) |
| `official_url` | The scheme's official website: https only, on the allowlist below |
| `apply_url` | The official online application page, or `null` if you apply at a branch/office |
| `run_by` | Optional. `"bank"` only for a bank-run scheme, which allows a public-sector bank domain |
| `finder` | `age_min`, `age_max` (null = no upper limit), `gender` (`any`/`female`/`male`/`transgender`), `occupation` (list of `schemes_common.OCCUPATIONS` keys or `["any"]`), `residence` (`any`/`rural`/`urban`), `states` (`["all"]` or state keys; for a state scheme only `["all"]` or `["<its key>"]`, and the finder shows it only when the visitor picks that state), optional `income_max` (rupees a year), optional `not_for_taxpayers` |
| `related_calculators` | Existing calculator slugs. The first one is "the scheme's calculator" and gets a "Scheme guide →" link |
| `related_schemes` | Other scheme slugs |
| `sources` | `[{"url", "title", "accessed": "YYYY-MM-DD"}]`, at least one, all official |
| `last_checked` | `YYYY-MM-DD`, not in the future. It is shown on the page, and a notice appears after 180 days |
| `confidence` | `verified`, `partly verified` or `to be confirmed` (shown on the page) |
| `notes` | Internal notes for editors. They are never rendered |

## Official-link allowlist (schemes_validate.py)

Every `official_url`, `apply_url` and source must use https and be on one of these (exact host or a subdomain; lookalikes fail):
`*.gov.in`, `*.nic.in` (includes myscheme.gov.in, india.gov.in, indiapost.gov.in), plus `pfrda.org.in`,
`npscra.nsdl.co.in`, `rbi.org.in`, `licindia.in`, `nabard.org`, `sidbi.in`, `mudra.org.in`, `standupmitra.in`.
Public-sector bank domains are allowed only when `"run_by": "bank"`. To add a host, edit `OFFICIAL_HOSTS` in
`schemes_validate.py`, and only for a body the Government runs or regulates.

State portals are usually on `*.gov.in` / `*.nic.in` (for example `wb.gov.in`, `up.gov.in`, `mahadbt.maharashtra.gov.in`)
and need nothing. A state portal on another domain goes in `STATE_OFFICIAL_HOSTS` in `schemes_validate.py`, keyed by
state key with a reason, for example `{'west-bengal': {'example.org': 'linked as its own portal from wb.gov.in'}}`.
Such a host is accepted only for that state's schemes, never for central schemes or other states. It is empty for now;
add a host only after the state's own gov.in / nic.in site confirms the portal.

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

No other file needs editing: the hub, finder, filters, menus and sitemaps pick the scheme up automatically.

## Adding a state's schemes

1. Create `states/<state-key>/` (the key from `schemes_common.STATES`, e.g. `west-bengal`, `uttar-pradesh`,
   `maharashtra`, `bihar`) and add one `<slug>.json` per scheme, with `"level": "state"`, `"state": "<state-key>"`,
   `finder.states` `["<state-key>"]` (or `["all"]`) and a `ministry` that names the state department
   ("Government of West Bengal, Department of …"). Use a slug that cannot clash with a central scheme (prefix it with
   the state if unsure, e.g. `wb-lakshmir-bhandar`; slugs are unique across all folders).
2. Validate and build as above. The first scheme of a state automatically creates:
   - the state hub `/<state-key>-government-schemes` in en/hi/bn: the state's schemes as cards, every central scheme as
     a compact list, a finder button with `?state=<state-key>`, other states with a hub, FAQs, BreadcrumbList
     (Home › Government schemes › <State>), CollectionPage/ItemList JSON-LD and the share image;
   - on `/government-schemes`: a "Schemes by state" box linking every state hub, a Central / State filter, and the state
     name badge on each state card (with no state files these are absent and the old "coming soon" box shows);
   - on the finder: state schemes grouped first under "<State> government schemes", then the central schemes;
   - on each state scheme guide: "Government of <State>" wording, breadcrumb Home › Government schemes › <State> ›
     scheme, a link to the state hub and a finder link with the state preselected;
   - sitemap.xml, sitemap.html, docs/url-map.txt and src/llms.njk entries.
3. Migrate every new and changed page: the scheme guides and state hubs (en/hi/bn), `government-schemes`,
   `scheme-finder` (en/hi/bn), `sitemap.html`, and the guides that list the new scheme in `related_schemes`
   (`git status` lists them).

## Removing a scheme or a state

The generator does not delete pages. After deleting a JSON file (or a whole state folder), delete its pages by hand:
`<slug>-scheme-guide.html` (and `hi/`, `bn/`), `res/og/<lang>/<slug>-scheme-guide.jpg`, `src/<lang>/<slug>-scheme-guide.njk`,
`src/_includes/styles/<lang>-<slug>-scheme-guide.njk` and `src/_includes/schema/<lang>-<slug>-scheme-guide.njk`; do the same
for `<state-key>-government-schemes` when the state has no scheme left. Then rebuild (the sitemaps, url-map, llms.txt and
the hub drop the pages by themselves) and migrate the changed pages, including `sitemap.html`. A new
`category` or `audience` key must first be added to `schemes_common.py`, with its en/hi/bn labels.
