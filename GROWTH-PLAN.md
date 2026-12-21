# Nivesguru Traffic Recovery Plan — target 8,500 visits/day

_Audit date: 6 Nov 2026 · Site: https://nivesguru.in (GitHub Pages, `main` branch, custom domain via `CNAME`)_

## 1. Where the site stands

**What is already good**
- 148 static pages (≈50 English + Hindi + Bengali versions), served from GitHub Pages with HTTPS and a custom domain.
- Almost every page has a title, meta description, canonical URL, Open Graph tags, hreflang (en / hi / bn), Breadcrumb + FAQ + Article schema.
- `robots.txt`, `sitemap.xml`, `ads.txt` (pub-1195438021979002), GA4 (`G-YHX88MXWW4`), AdSense Auto Ads and the Funding Choices consent script are all in place.

**Why traffic and earnings dropped**

| # | Problem | Impact |
|---|---------|--------|
| 1 | **Income tax calculator gave wrong answers.** It charged the top slab rate on the whole income (₹10 lakh → ₹2 lakh tax), used pre-2023 slabs, and had no rebate, standard deduction or cess. | This is the highest-volume keyword family on the site and peaks in July (ITR season). Wrong results → users bounce → Google drops the page. |
| 2 | **GST calculator still offered 12% and 28%.** GST 2.0 (22 Sep 2025) moved most goods to 5% / 18% / 40%. | Outdated tool, outdated content. |
| 3 | **Content looks stale.** Meta/schema dates are 2023–2024, text says "2023-24", sitemap `lastmod` is Feb–May 2024. | Google rewards fresh finance (YMYL) content; CTR drops when snippets show old years. |
| 4 | **Missing the biggest salary-related calculators**: in-hand salary, EPF, HRA, gratuity, step-up SIP, CAGR. | These are among the highest-volume calculator searches in India; competitors own them. |
| 5 | **SGB traffic is gone.** The government stopped new Sovereign Gold Bond tranches, so the old SGB pages lost their seasonal spikes. | A big chunk of the old 8.5K/day peak likely came from SGB + ITR deadline spikes. |
| 6 | **Weight and speed.** `privacy-policy.html` was 1.6 MB (a formatter put every word on its own indented line). Large PNGs (`nivesguru.png` 1 MB, `nivesguru-1.png` 1.3 MB). Bootstrap CSS + Chart.js 2.5 render-blocking. | Hurts Core Web Vitals on mobile, the main Indian traffic source. |
| 7 | **No manual ad units.** Every in-content `<ins class="adsbygoogle">` is commented out; earnings depend fully on Auto Ads. | Fine once traffic returns, but check Auto Ads settings (below). |

## 2. Goal math

- Target: **8,500 visits/day ≈ 255K/month**.
- Realistic path: ~1,500/day by month 2, ~4,000/day by month 4, **8,500+/day in the July 2027 ITR season**, then holding 6–8K/day off-season.
- The biggest levers are (a) income tax + salary tools ranking in July and Jan–Mar, (b) evergreen investment calculators (SIP, PPF, FD, EMI, EPF), (c) quarterly rate-update freshness.

## 3. The plan

### Phase 0 — Done in this branch (code changes)
- [x] **Income tax calculator rebuilt** for FY 2026-27 / FY 2025-26: Budget 2025 new-regime slabs (0–4L nil … 24L+ 30%), ₹75K / ₹50K standard deduction, Section 87A rebate up to ₹12L with marginal relief, old regime with age-based exemption, 80C/80D/HRA/home-loan/NPS deductions, surcharge with marginal relief, 4% cess, slab-wise breakdown, old-vs-new comparison.
- [x] **GST calculator rebuilt** for GST 2.0 (5 / 18 / 40%, plus 0.25 / 3%), add or remove GST, CGST/SGST/IGST split.
- [x] **6 new calculators** with full guides, FAQs and schema: In-hand Salary, EPF, HRA (8-metro rule from FY 2026-27), Gratuity (incl. Labour Code notes), Step-up SIP, CAGR.
- [x] New pages linked from every English page (nav menu + related-links block) and the homepage.
- [x] `sitemap.xml` refreshed (new pages, current `lastmod`), stale "2023-24" labels updated, `dateModified` refreshed on edited pages.
- [x] `privacy-policy.html` shrunk from 1.6 MB to 176 KB (same text).
- [x] **SSY calculator fixed**: it used 8%; the current rate is 8.2% (English, Hindi, Bengali).
- [x] **Broken structured data fixed** on the 3 PNB FD pages (a line break inside JSON made Google ignore it).
- [x] Proper 1200×630 share images for the 8 rebuilt/new pages (the old income tax and GST og:images pointed to files that did not exist).
- [x] RSS feed and `urllist.txt` updated with the new pages.

### Batch 2 — done 12 Nov 2026
- [x] **SGB pages** (English, Hindi, Bengali): removed the stale "next issue 2023-24" claims; now explain that no new tranche has been issued since Feb 2024 and how premature redemption works (e.g. ₹14,167/gram on 2 Nov 2026).
- [x] **MSSC pages**: clear "closed to new deposits since 31 March 2025" notice in all three languages, with links to alternatives.
- [x] **Removed self-written star ratings** from structured data on 8 pages (fake "80 reviews" on the homepage/bank page, product ratings on SGB). Google treats these as spam and can penalise the whole site.
- [x] **4 more calculators**: Home loan EMI with prepayment, Retirement (corpus + step-up SIP), XIRR (with SIP auto-fill), Post Office RD (6.7%).
- [x] Fixed a bug where year-by-year tables on Step-up SIP and CAGR stayed empty.
- [x] Page generator saved in `tools/page-generator/` so new calculators can be built the same way.

### Batch 3 — 10 Dec 2026 (quality clean-up + tax season)
- [x] **Wrong calculator results fixed:** all FD calculators (6 pages × 3 languages) used simple interest; banks compound quarterly (₹1 lakh, 7%, 5 yrs: ₹41,478 interest, not ₹35,000). SBI RD calculator applied simple interest to one instalment. Savings-account and MSSC calculators now compound quarterly too (MSSC matches India Post's ₹2,32,044).
- [x] **Wrong formulas rewritten** (EN/HI/BN): RD, simple interest, SSY, PPF, NPS, APY, PMJJBY, PMSBY, SGB. Hindi pages had transliterated variables ("एम = पी"); the Hindi APY page called itself "ओपियम (opium) कैलकुलेटर".
- [x] **Wrong facts fixed:** SCSS "interest is tax-free" (it is taxable; TDS threshold ₹1 lakh), RD "80TTA ₹10,000" (savings accounts only), SCSS 8.3% on hi/bn pages (8.2%), SSY 7.6% example, "As of 2023" and leftover "[X%]" placeholders.
- [x] **Removed pasted AI-assistant text** ("As of my last update in September 2021…") from the PMJJBY pages in 3 languages.
- [x] Footer "© 2024" → 2026 on 151 pages; dateModified/lastmod refreshed on 88 edited pages.
- [x] **Layout bug:** results overflowed their card on salary, EPF, home loan, XIRR (desktop and phone). Fixed in theme.css.
- [x] **New: 80C Tax-Saving Planner** for the Jan–Mar rush (80C/80D/NPS, old vs new regime, what the remaining room really saves).

### Batch 4 — 10 Dec 2026 (Hindi)
- [x] Hindi income tax calculator (`/hi/income-tax-calculator`) and Hindi 80C planner (`/hi/80c-tax-saving-calculator`), written in natural Hindi, linked both ways with the English pages (hreflang + language switcher), added to all Hindi menus, the Hindi homepage, sitemaps and search.
- [x] Page generator supports Hindi (`lang='hi'`); "Lower tax" badge localized.
- [x] Scheduled: small-savings rate update on 1 Jan 2027, Budget update on 1 Feb 2027.

### Batch 5 — 21 Dec 2026 (Jan–Mar tax season)
- [x] **Old vs new regime break-even calculator** (`/old-vs-new-tax-regime-calculator`): both taxes, the deductions needed for the old regime to win at your salary, and a break-even table by salary.
- [x] **Rent receipt generator** (`/rent-receipt-generator`): 12 monthly receipts for HRA proof, print/PDF, PAN, revenue stamp and 194-IB notes; nothing leaves the device.
- [x] **Advance tax calculator** (`/advance-tax-calculator`): instalments for FY 2026-27, the amount due by 15 March 2027, 234C/234B interest, senior-citizen and 44AD/44ADA cases.
- [x] All three in English, Hindi and Bengali with hreflang, FAQ/Article/Breadcrumb/WebApplication schema, share images, sitemap, RSS, search, every menu, home pages and related links on the HRA/salary/tax/80C pages.

### Batch 6 — 22 Dec 2026
- [x] **NPS vs PPF vs EPF calculator** (`/nps-vs-ppf-vs-epf-calculator`) in English, Hindi and Bengali: corpus, tax-free lump sum, pension and lock-in for the same monthly amount.
- [x] **Bengali income tax calculator** (`/bn/income-tax-calculator`); hreflang now links all three languages.
- [x] English NPS page updated for the December 2025 exit rules (80% lump sum / 20% annuity for private-sector members, 20% annuity slider minimum); phone layout overflow fixed.

### Batch 7 — 22 Dec 2026
- [x] **Car loan EMI**, **personal loan EMI**, **DA calculator** (63% from July 2026, arrears, 8th Pay Commission fitment estimate) and **leave encashment** (₹25 lakh exemption) calculators, each in English, Hindi and Bengali.
- [x] Highlighted result boxes on NPS vs PPF vs EPF, home loan and retirement pages no longer show a wrong "Lower tax" badge.

### Batch 8 — 22 Dec 2026
- [x] **FD calculators for HDFC, ICICI, Axis, Kotak, Canara and IDBI Bank** in English, Hindi and Bengali (maturity, monthly/quarterly payout, senior-citizen rate, TDS check), linked from the existing bank FD pages and menus.

### Batch 9 — 22 Dec 2026
- [x] **Seven category hub pages** in English, Hindi and Bengali (`/tax-calculators`, `/loan-emi-calculators`, `/bank-deposit-calculators`, `/post-office-scheme-calculators`, `/retirement-pension-calculators`, `/salary-calculators`, `/sip-mutual-fund-calculators`) with CollectionPage/ItemList markup, linked from a "Browse by category" row on each home page.

### Batch 10 — 22 Dec 2026
- [x] **RD calculators for HDFC, ICICI, Axis, Kotak, Canara and IDBI Bank** in English, Hindi and Bengali, linked from the existing RD pages, menus and the bank deposits category page.

### Batch 11 — 22 Dec 2026
- [x] **Savings account interest calculators for HDFC, ICICI, Axis, Kotak, Canara and IDBI Bank** in English, Hindi and Bengali (FD comparison, 80TTA/80TTB). All six banks now have FD, RD and savings pages.

### Batch 12 — 22 Dec 2026
- [x] **SGB redemption calculator** in English, Hindi and Bengali: RBI redemption value, interest, and tax after the 1 April 2026 rule change (early redemption and exchange-bought bonds taxed at 12.5%). Default price is the RBI price reported for the 16 Dec 2026 window; update it when RBI announces new prices.

### Batch 13 — 25 Dec 2026: festival wish pages
- [x] **Wish pages with a free name card maker** for Makar Sankranti, Republic Day and Saraswati Puja / Vasant Panchami, plus a `/wishes` hub, in English, Hindi and Bengali. URLs carry no year: each season, update the date and year, add a few new wishes and refresh `dateModified`. Card maker: `assets/js/wish-card.js`; generator: `tools/page-generator/p_wishes.py`. Next: Holi and Women's Day by early February.

### Batch 14 — 25 Dec 2026: whole-year wish calendar
- [x] Christmas (2026), New Year, Lohri, Netaji Jayanti, National Girl Child Day, Women's Day and Holi wish pages (en/hi/bn). The `/wishes` hub is now grouped by month. Ten new card designs.
- [x] Reusable tooling: `wishes_data/` (one module per part of the year), `validate_wishes.py`, `wire_wishes.py` (sitemap, search, llms, sitemap.html), `og_wishes.cjs`. Yearly refresh steps: `docs/WISHES-YEARLY.md`.
- [x] Rest of the year: Maha Shivratri, Eid ul-Fitr, Chaitra Navratri/Gudi Padwa/Ugadi, Baisakhi, Ambedkar Jayanti, Poila Baisakh, Ram Navami, Akshaya Tritiya, Mother's Day, Rabindra Jayanti, Bakrid, Father's Day, Yoga Day, Guru Purnima, Friendship Day, Independence Day, Raksha Bandhan, Janmashtami, Ganesh Chaturthi, Teachers' Day, Mahalaya, Navratri, Gandhi Jayanti, Durga Puja, Dussehra/Bijoya, Karva Chauth, Dhanteras, Diwali/Kali Puja, World Savings Day, Bhai Dooj/Bhai Phonta, Chhath, Children's Day. 42 occasions x 3 languages = 126 pages, plus 3 hubs.
- [x] 26 Dec: wish pages redesigned on theme v3 (header, search, dark mode were missing because the post-processing pipeline was skipped; `build_taxseason.sh` now always wires and themes them). Wish cards in a grid with Copy / Use on card / per-wish WhatsApp share (GA4 `wish_share_whatsapp`), sticky card preview, jump chips, money-tip callout, related festivals with dates; hub has month chips and an "up next" strip. All 419 pages now load one theme version (`?v=5`, matching the service-worker precache).
- [ ] Owner: request indexing in Search Console about 3 to 4 weeks before each date (next: New Year, Lohri, Makar Sankranti, Republic Day).

### Wish system: growth backlog (full detail in `docs/WISH-PAGES-HANDOFF.md`, Section 17)
- [x] UTM-tagged share links (`utm_source` share/copy/whatsapp, `utm_campaign=<slug>`) so GA4 can measure the share loop.
- [x] P0 (26 Dec): personalised greeting links (`?to=&from=&w=`, noindex variants, greeting strip, "For <name>" on the card), seasonal home banner (en/hi/bn, next occasion within 21 days), `.ics` calendar files per occasion and for the whole year, countdown chip.
- [x] P0 (26 Dec): static sample-card WebP per page as the card-maker poster (fast first paint, indexable) + `image:image` entries in sitemap.xml; hub ItemList schema; editorial policy page (en/hi/bn) linked from every wish page.
- [ ] Owner: a fuller author bio page (real credentials only).
- [x] P0 (26 Dec): pre-publish QA gate `scripts/qa-wishes.cjs` (every wish page at 390/1280 px + functional tests). Runs locally before each publish because GitHub Actions is locked; move it into CI when Actions is back.
- [x] P1 (26 Dec): Bold/Light card styles, photo and shop-logo on the card (stays on the device), 5-second animated video card (MP4 where supported, else WebM), countdown chip, hub ItemList schema.
- [ ] P1: long-tail sub-pages for Diwali/Durga Puja (for boss, employees, customers) once Search Console shows the queries; Web Stories.
- [x] P1 (26 Dec): 10 new occasions × en/hi/bn (Pongal, Valentine's Day, Easter, New Financial Year, Bohag Bihu, Buddha Purnima, Jamai Shashthi, Onam, Kojagari Lakshmi Puja, Guru Nanak Jayanti): 52 occasions, 156 pages. Dates flagged in the pages where calendars differ (Bohag Bihu 14/15 Apr, Jamai Shashthi 9/10 Jun, Guru Nanak Jayanti 13/14 Nov).
- [x] Yearly refresh: `next_year_dates.py` + scheduled task on 1 Oct 2027 that prepares the 2028 refresh on a branch for owner review.
- [x] Evergreen (26 Dec): Birthday (77 wishes, 16 sections) and Anniversary (66 wishes, 14 sections incl. work anniversary) in en/hi/bn, no year in URL/title, an "Any day" group on the hub, linked from every festival page; money tips: a child's birthday SIP/SSY, retirement check, couple goals, emergency fund.
- [x] 26 Dec: GA4 confirmed on all 165 wish/hub/editorial pages (one ID; QA gate enforces it). Strategic internal links: occasion-matched calculator block (5 tools + Money Hub), an inline link after the 2nd wish section, and a next-step nudge after a card is saved/shared — 7–8 calculator links per page (was 1–3). Clicks tracked as `wish_to_calculator` with placement. Owner: mark it a key event in GA4.
- [ ] P2: retirement, congratulations (new job/home/baby) and good-morning pages, only if the birthday/anniversary pages earn traffic first.
- [ ] P1 (owner): WhatsApp channel, Instagram carousels, Shorts/Reels and Pinterest pins on the Section 9 timeline (T−7 and T−1 days).
- [ ] Targets: share rate ≥ 15%, viral coefficient ≥ 0.3, tip-block CTR ≥ 3%, all wish URLs indexed within 4 weeks.

### Batch 15 — 21 Dec 2026 (Search Console: 13.2k impressions, 7 clicks, avg position 40)
- [x] **New EPS pension calculator** (`/pension-calculator`) for "pension calculator" (275 impressions/28 days, no page). Linked from every English menu, homepage, search, EPF and gratuity pages.
- [x] **SCSS duplicate merged:** `/scss-interest-rate-calculator` was a near-copy of the main SCSS page with the same description; it now points its canonical to `/senior-citizens-savings-scheme-scss-calculator`.
- [x] **Wrong fact fixed:** SCSS limit said ₹15 lakh; it is ₹30 lakh since April 2023.
- [x] **Broken titles fixed:** 7 pages showed "&amp;amp;" in Google (retirement, salary, income tax, gratuity, GST, XIRR, Money Hub).
- [x] Titles/descriptions for SCSS, RD, BOB FD, SBI savings and SGB: kept the 26 Dec rewrite from main; fixed its "&amp;amp;" titles.

### Still to fix
- Hindi/Bengali versions of the 10 new calculators and the rebuilt income tax/GST pages.

### Phase 1 — Owner actions, this week (needs your Google logins)
1. **Merge this branch into `main`** so GitHub Pages publishes it. Then open https://nivesguru.in/income-tax-calculator and check it loads.
2. **Google Search Console**
   - Sitemaps → resubmit `https://nivesguru.in/sitemap.xml`.
   - URL Inspection → "Request indexing" for: `/income-tax-calculator`, `/gst-calculator`, `/salary-calculator`, `/epf-calculator`, `/hra-calculator`, `/gratuity-calculator`, `/step-up-sip-calculator`, `/cagr-calculator`, `/`.
   - Pages report: fix anything under "Crawled – currently not indexed" and "Duplicate without user-selected canonical".
   - Performance report: export the last 16 months, find pages that lost the most clicks — those are the next refresh targets.
   - Check Manual actions + Security issues are empty.
3. **AdSense**
   - Ads → By site → nivesguru.in → Auto ads ON with **in-page, anchor and vignette** formats; ad load at least the middle setting.
   - Sites → confirm `ads.txt` status is "Authorized".
   - Policy center → resolve any page-level restrictions.
   - Turn on "Optimize ads with experiments".
4. **GitHub Pages settings**: confirm source = `main` / root, custom domain `nivesguru.in`, "Enforce HTTPS" ticked.

### Phase 2 — Content engine, weeks 2–8
Publish **2 new calculators per week** using the same template as the new pages (calculator + 1,000-word guide + FAQ schema). Priority order by Indian search demand:

~~1. Home loan EMI with prepayment · 2. Retirement · 3. XIRR · 4. Post Office RD~~ (done) · ~~5. NPS vs PPF vs EPF comparison~~ (done 22 Dec 2026) · ~~6. Car loan & personal loan EMI · 7. DA calculator (8th Pay Commission) · 8. Leave encashment~~ (done 22 Dec 2026, EN/HI/BN) · ~~9. Old vs new regime break-even · 10. Advance tax · 11. Rent receipt generator~~ (done 21 Dec 2026, EN/HI/BN) · 12. SGB redemption value calculator (existing holders still search this; SGB pages already explain it).

**Refresh calendar (freshness = rankings):**
| When | What to update |
|------|----------------|
| ~1 Jan, 1 Apr, 1 Jul, 1 Oct | Small-savings rates (PPF, SSY, SCSS, NSC, KVP, MIS, TD, RD) — update pages + `dateModified` + sitemap `lastmod` the same day and post on social. |
| 1 Feb (Budget) | Income tax, salary, HRA, capital gains pages within 48 hours. |
| June–July | ITR season: homepage banner to income tax calculator; publish "ITR last date" post. |
| Jan–Mar | Tax-saving season: 80C, ELSS, PPF, NPS pages. |
| Bank rate changes | SBI/PNB/BOB/BOI/UBI FD & RD pages. |

### Phase 3 — Distribution & authority, ongoing
- **YouTube Shorts / Instagram Reels** (accounts already exist): 30-second "How much tax on ₹15 lakh salary?" style clips that link to the calculator. One per new page.
- **Quora / Reddit (r/IndiaInvestments, r/personalfinanceindia)**: answer questions with a worked example; link only where it helps.
- **WhatsApp share button** on result panels (finance results get shared in family groups).
- **Backlinks**: list the site on free-tools directories, college finance clubs, and pitch guest posts to personal-finance blogs.
- **Hindi + Bengali versions** of the 6 new calculators (the hi/bn pages already have hreflang wiring — copy the pattern).

### Phase 4 — Technical
**Done (design system v2, see `DESIGN-SYSTEM.md`):**
- [x] One theme on all 152 pages: sticky navbar, calculator search (`/` or Ctrl+K), dark mode, language switch, new homepage hero.
- [x] Bootstrap 5.3.3 + Inter font self-hosted (no render-blocking third-party CSS); Bootstrap JS deferred; Wikimedia background image removed.
- [x] Images below the fold lazy-loaded; large SVG illustrations optimised (−16%); sharper navbar logo.
- [x] New service worker: always-fresh pages, cached static files, offline page; old stale caches cleared. Manifest no longer blocks the install prompt.
- [x] Lighthouse (local): SEO 100, accessibility 98–100, CLS 0. Fixed broken image/icon paths on Hindi/Bengali pages and a script error on the bank balance pages.

**Still to do:**
- Load Chart.js with `defer` (needs each legacy page's inline script moved into a `DOMContentLoaded` handler) or replace it with the CSS bars used on the new pages.
- Remove unused files from the repo root (`*.zip`, duplicate SVG/PNG variants).
- After merging, run PageSpeed Insights on the top 10 pages (third-party ad scripts could not be measured from the sandbox).

## 4. KPIs to watch weekly (Search Console + GA4 + AdSense)
| Metric | Now | Month 2 | Month 4 | July 2027 |
|--------|-----|---------|---------|-----------|
| Visits/day | low | 1,500 | 4,000 | 8,500+ |
| Indexed pages | ~148 | 160+ | 180+ | 200+ |
| Avg. position (top 20 queries) | — | < 20 | < 10 | < 5 |
| Page RPM (AdSense) | — | track | track | track |

## 5. Notes
- SEO changes usually take **4–12 weeks** to show in rankings. Do not undo changes if week 1 looks flat.
- Rates used on the new pages (Nov 2026): EPF 8.25% (FY 2025-26), PPF 7.1%, SSY/SCSS 8.2%, NSC 7.7%, KVP 7.5%, MIS 7.4%. Re-check each quarter.

## Search Console clean-up (26 Dec 2026)
- [x] Merged the 99 per-bank FD/RD/savings pages (11 banks x 3 products x 3 languages) into 3 calculators with a bank picker per language: `bank-fd-calculator`, `bank-rd-calculator`, `bank-savings-interest-calculator`. Google was treating the bank pages as near-duplicates ("Crawled - currently not indexed"). Old pages stay online with `noindex, follow` and a notice; all menus, chips, hubs, search, sitemap and llms point to the new pages (`#hdfc` preselects the bank). Generator: `tools/page-generator/p_bankhub.py`; retirement: `retire_banks.py` (runs last in `build_taxseason.sh`).
- [x] Correction, same day: the older English SBI, PNB, Bank of Baroda, Bank of India and Union Bank pages (15) and Hindi SBI FD/RD/savings and PNB RD (4) were indexed and earning search impressions, so they stay indexed with a "compare with 10 other banks" note (`tools/page-generator/retire_banks_keep.py`). The other 80 near-duplicate bank pages stay retired.
- [x] Search snippets rewritten for the pages with the most impressions and fewest clicks (`seo_snippets.py`): Post Office MIS, SCSS, SGB, bank balance check, the kept bank pages, RD/FD/savings, APY, KVP, PMJJBY, Post Office TD, Bengali compound interest (adds "মুনাফা"), Hindi SGB and SCSS. Fixed: SCSS limit ₹30 lakh (was ₹15 lakh); stale SGB issue text removed; duplicate SCSS page canonical to the main one.
- [x] Post Office MIS page deepened (`tools/page-generator/mis_deep.py`, re-run after a rate change): monthly-income table for ₹1–15 lakh, "how much to deposit" tool (GA4 `mis_goal_calc`), MIS vs SCSS vs Post Office TD vs bank FD table, retiree example, 3 new FAQs. Rates come from the site's own rate-check lines.
- [x] SBI FD/RD/savings pages deepened (`tools/page-generator/sbi_deep.py`): calculators now update live with sensible ranges and ₹ formatting; maturity tables across a range of rates (no single quoted SBI rate, since we can't verify sbi.co.in from the build machine); SBI rules, tax/TDS, DICGC, comparisons and FAQs.
- [x] Bengali compound interest page: "মুনাফা" wording for Bangladesh/school-maths searches, step-by-step চক্রবৃদ্ধি মুনাফা example, growth table, 3 FAQs (`rc_invest.py`).
- [x] Pipeline fix: `inject_links_8/10/11.py` and `wire_wishes.py` were re-adding content on every run (duplicate bank-link paragraphs, home-page cards, wish search entries). Guards fixed; `dedupe_pipeline.py` runs last and removes leftovers. Running `build_taxseason.sh` twice now gives identical output.
- [x] Hindi SCSS (`p_scss_hi.py`): title/H1 lead with "वरिष्ठ नागरिक बचत योजना", payout table ₹1–30 lakh, deposit-for-monthly-income guide, SCSS vs MIS vs FD table, SCSS+MIS monthly plan, 2 FAQs. Hindi SGB (`rc_po.py`): "बांड" spelling, redemption-year table, returns-by-price table, 3 FAQs.
- [x] English SCSS (`scss_deep.py`): payout table to ₹30 lakh, deposit-for-income tool (`scss_goal_calc`), 4-way comparison, couple example, FAQs; joint-account wording corrected (spouse only).
- [x] English SGB (`sgb_deep.py`): redemption call-out, redeem-year table, gain-by-price table, FAQs; text about new issues rewritten (none since Feb 2024); online-discount tick box now subtracts ₹50 from the price entered.
- [x] PNB/BoB/BoI/Union FD, RD and savings pages (`bank_deep.py`, uses `sbi_deep.py` helpers): live calculators, rate-range tables, generic rules, FAQs; RD 'total investment' bug fixed (was monthly × 12 regardless of years).
- [x] Hindi SBI FD/RD/savings and PNB RD (`bank_deep_hi.py` via `rc_bank.py`): rate-range tables, rules, tax/TDS, DICGC, Post Office comparison, FAQs. `retire_banks.py` keeps the compare note when body links also use `ng-compare`.
- [x] Post Office TD/RD (`po_td_rd_deep.py`): interest and maturity tables from the rate-check lines, rules, comparisons, FAQs; TD calculator now uses current rates and the yearly-payout method.
- [x] APY/KVP (`apy_kvp_deep.py`): APY contribution table read from the page's own PFRDA chart, rules, FAQs, taxpayer-rule fixes; KVP doubling table, comparison, wrong 80C claim removed, calculator tenure fixed (115 months).
- [x] Hindi/Bengali MIS (`p_mis_hi.py`, `p_mis_bn.py`, `mis_rates.py`): payout table ₹1–15 lakh, deposit tool, comparison, couple example, FAQs.
- [x] SBI savings garbled FAQ rewritten; MSSC FAQ data synced (scheme closed since 31 March 2025 on all languages).
- [x] Hindi/Bengali Post Office TD and RD (`p_td_hi/bn.py`, `p_rd_hi/bn.py`, `td_rd_rates.py`): interest and maturity tables from the English rate-check lines, rules, comparisons, FAQs; TD calculator uses yearly payout (`regional2.py`).
- [x] Hindi/Bengali APY and KVP (`p_apy_kvp_hi/bn.py`, `apy_kvp_rates.py`): contribution table from the official chart, doubling table, comparison, rules, FAQs.
- [x] Hindi/Bengali MIS old text follows live rates (`mis_rates.live`); English SCSS duplicate FAQs removed; English PO RD rule lists merged.
- [x] Tax season, English: HRA, EPF, gratuity (`tax_deep_a.py`) and capital gains, TDS, salary (`tax_deep_b.py`): worked tables, rules, FAQs. Gratuity rounding fixed (more than 6 months, en/hi/bn); capital-gains calculator moved to the July 2024 rules; TDS calculator row lookup and thresholds fixed. Re-run these scripts after rebuilding p_hra/p_epf/p_gratuity/p_salary.
- [x] VAT and service tax pages rewritten (`oldtax_rewrite.py`): GST replaced them on 1 July 2017.
- [x] Hub guides on 6 English hubs (`hub_guides.py` via `p_hubs.py`).
- [x] Investment calculators (`invest_deep.py`): SIP, step-up, lumpsum, SWP, CAGR, XIRR worked tables, comparisons, FAQs; SIP rate parseInt bug fixed; return claims removed. Re-run after rebuilding p_stepup/p_cagr/p_xirr.
- [x] Article JSON-LD url fixed on 4 pages that pointed at another page.
- [x] Budget prep: tax rules for FY 2026-27 in `tools/page-generator/tax_rules.py`; `tax_apply.py` (also run by `build_taxseason.sh`) writes `assets/js/tax-rules.js` and the slab/break-even/advance-tax tables on 11 pages; `calc-core.js` reads `window.NG_TAX`. Draft `budget_2027_draft.py` → `tools/page-generator/drafts/budget-2027.html` (not live). Budget-day steps are in the draft's header.
- [ ] Budget day (1 Feb 2027): owner confirms announced changes; publish the Budget 2027 page; switch calculators only when pages move to FY 2027-28.
- [ ] Owner: check every number on `bank-balance-check` against the banks' own sites.
- [x] Redirects for the two 404s Google reported: `/fd-calculator` and `/sukanya-samriddhi-`.
- [x] Sitemap resubmitted (owner, 26 Dec): read the same day, 451 pages.
- [ ] Owner: request indexing for `/bank-fd-calculator`, `/money-hub`, `/80c-tax-saving-calculator`, `/hi/income-tax-calculator`, `/wishes`.
- [ ] Owner: in 3–4 weeks, re-export "Crawled - currently not indexed" to see whether Hindi/Bengali pages start getting indexed.

## 31 Dec 2026: parallel batch (live)
- Bengali 80C planner; Hindi/Bengali XIRR pages; Hindi/Bengali hub guides (12 hubs). 474 pages.
- Hindi/Bengali deep upgrades: HRA, EPF, gratuity, salary, TDS, capital gains, SIP, step-up SIP, lumpsum, SWP, CAGR.
- English deep upgrades: loan EMI (4), GST, DA, leave encashment, retirement, NPS vs PPF vs EPF, FD, RD, savings,
  compound/simple interest, inflation, bank FD/RD/savings hubs, PPF, SSY, NSC, NPS, PMJJBY, PMSBY.
- Calculator fixes: old-vs-new break-even rounding; hi/bn salary defaults; EMI totals; compound quarterly = 4/yr;
  inflation today's value; RD total invested; PPF tenure; NPS return and age; SGB exchange-bought short-term tax.
- Install-app prompt on every page (button + card, en/hi/bn; GA4 `pwa_*` events). Money Hub restyled on the v3 design system.
- [ ] Owner: mark `pwa_installed` as a GA4 key event.
- [ ] Owner: confirm the "facts to confirm" list in the private plan file (NSC/NPS/PPF/SSY rules, DA pay-matrix figures, PMSBY tax).
- Next (running): Hindi/Bengali versions of the new English deep pages; site-wide design audit.
