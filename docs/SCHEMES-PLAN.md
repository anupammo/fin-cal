# Government schemes phase: plan

Goal: a trustworthy, easy-to-use guide to central and state government schemes that help Indian
families improve their finances, health, housing, education, work and old-age security. It covers
what each scheme gives, who can apply, how to apply (official route only) and the documents needed,
in English, Hindi and Bengali. The guide links to the site's calculators where they exist
(APY, PMSBY, PMJJBY, SSY, PPF, SCSS, NSC, KVP, MIS, NPS, EPF).

## Principles (non-negotiable)
- **Official sources only** for every fact: myscheme.gov.in, india.gov.in, the ministry or department
  site, pib.gov.in, gazette notifications, and state government portals. Each fact is confirmed by
  two sources where possible.
- **Dated:** every scheme page shows "Last checked <date> · Source: <official site>".
- **Nothing invented:** amounts, ages, income limits and deadlines come only from the sources. If
  something is unclear or may have changed, mark it "to be confirmed" rather than guess.
- **Apply only through official portals or offices.** Every page carries a warning about fake agents,
  fees and lookalike websites. Never link to agents or paid middlemen.
- **Never ask visitors for personal data.** No Aadhaar, account numbers, OTPs or phone numbers. The
  scheme finder asks only broad, optional questions (age band, state, occupation, income band) and
  runs entirely in the browser, with nothing stored or sent.
- **Neutral, non-political wording.** No party names or leaders' praise; describe schemes as
  "Government of India" or "Government of <State>".
- **Kept current:** a scheduled review of each scheme's data, and pages flag data older than 180 days.

## Structure
- `/government-schemes`: hub, with search and filters by category, state and who it is for.
- `/government-schemes/<slug>`, or the flat `/<slug>-scheme` to match the site's URL style (decide
  in phase 1). One page per scheme with these sections:
  - What you get
  - Who can apply
  - Who cannot
  - How to apply (online and offline, official links)
  - Documents
  - Status check
  - Helpline
  - Related schemes and calculators
  - FAQs
  - Sources and last checked
- `/scheme-finder`: an on-device eligibility checker that lists schemes to look at, each with its
  official apply link.
- State hubs: the flat `/<state-key>-government-schemes` (for example `/west-bengal-government-schemes`; a
  subfolder would be missed by the pipeline, see `schemes_data/README.md`), listing the state's schemes plus the
  central schemes available there. A state gets its hub as soon as it has one scheme file.
- Hindi `/hi/...` and Bengali `/bn/...` for every page, written natively with Western digits.

## Data model
`tools/page-generator/schemes_data/central/<slug>.json` and `schemes_data/states/<state>/<slug>.json`:
- `name_en`, `name_hi`, `name_bn`, `level` (central or state), `state`, `ministry`, `category`
  (social security, health, housing, agriculture, women and girls, children and education,
  employment and business, pension, food, energy, savings, disability, minorities, others)
- `benefits`, `eligibility`, `exclusions`, `how_to_apply`, `documents`, `status_check`, `helpline`,
  `official_url`, `apply_url`
- `finder` tags: age range, gender, occupation, income, residence (rural or urban), state
- `related_calculators`, `faqs`
- `sources`: a list of (url, title, accessed date)
- `last_checked`, `confidence` (verified, partly verified or to be confirmed)

## Phases
1. **Foundation:** data model, generator, page template, hub, scheme finder and validation script,
   built with the schemes already covered by calculators (APY, PMSBY, PMJJBY, SSY).
2. **Central batch 1:** about 40 flagship central schemes, researched from official sources.
   Examples: PM-JAY / Ayushman Vay Vandana, PMJDY, PM-KISAN, PMFBY, KCC, PMAY-U 2.0, PMAY-G, PMUY,
   PM Mudra, Stand-Up India, PMEGP, PM Vishwakarma, PM SVANidhi, PM-SYM, PM-KMY, NSAP pensions,
   PMGKAY, PM Surya Ghar, the National Scholarship Portal, PM Vidyalaxmi, and the savings schemes.
3. **States batch 1:** the largest states first (Uttar Pradesh, Maharashtra, Bihar, West Bengal,
   Madhya Pradesh, Rajasthan, Tamil Nadu, Karnataka, Gujarat, Andhra Pradesh, Telangana, Odisha,
   Kerala, Jharkhand, Assam, Punjab, Haryana, Chhattisgarh, Delhi), with 10–20 flagship schemes each.
4. **The remaining states and UTs,** then more central schemes.
5. **Upkeep:** scheduled reviews, budget-day and state-budget updates, and new-scheme pages.

## Verification for every batch
- A schema check: every fact field has a source, and every page shows a last-checked date.
- Pipeline idempotent; JSON-LD valid (no Product or Rating schema; FAQPage only for visible FAQs);
  links checked; pages screenshot-checked in all three languages.
- Spot-check 10% of facts by hand against the official source before publishing.
