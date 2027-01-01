#!/usr/bin/env bash
# Rebuild the tax-season pages and run the page pipeline (see README.md). Safe to re-run.
set -euo pipefail
cd "$(dirname "$0")"
NG_DATE="${NG_DATE:-2026-12-21}" python3 p_taxseason.py
NG_DATE=2026-12-22 python3 p_compare.py
NG_DATE=2026-12-22 python3 build.py p_tax_bn
NG_DATE=2026-12-31 python3 build.py p_80c_bn
NG_DATE=2026-12-22 python3 p_batch7.py en && NG_DATE=2026-12-31 python3 p_batch7.py hi bn
NG_DATE=2027-01-01 python3 p_80d.py
NG_DATE=2026-12-22 python3 p_bankfd.py
NG_DATE=2026-12-22 python3 p_bankrd.py
NG_DATE=2026-12-22 python3 p_banksb.py
NG_DATE=2026-12-22 python3 p_sgbred.py en && NG_DATE=2026-12-31 python3 p_sgbred.py hi bn
NG_DATE=2027-01-01 python3 p_elss.py  # ELSS calculator (en/hi/bn)
NG_DATE=2027-01-01 python3 p_pord_hibn.py  # Post Office RD calculator (hi/bn); rate from the English page
NG_DATE=2027-01-01 python3 p_legal_hibn.py  # privacy policy and terms (hi/bn)
python3 schemes_validate.py && NG_DATE=2027-01-01 python3 p_schemes.py  # government schemes: guides, hub, finder (en/hi/bn) from schemes_data/
NG_DATE=2026-12-25 python3 p_wishes.py && NG_DATE=2026-12-25 python3 p_editorial.py && NG_DATE=2026-12-25 python3 wire_wishes.py >/dev/null
NG_DATE=2026-12-26 python3 p_bankhub.py
NG_DATE=2026-12-31 python3 build.py p_xirr_hi p_xirr_bn >/dev/null
python3 desc_overrides.py >/dev/null  # first pass, so the hub cards below read the same descriptions
NG_DATE=2026-12-22 python3 p_hubs.py
python3 inject_links.py >/dev/null && python3 inject_links_2.py >/dev/null
python3 ../apply-theme.py >/dev/null && python3 fix_logo.py >/dev/null
python3 ../pwa-head.py >/dev/null && python3 ../inject-hub-nav.py >/dev/null
python3 inject_links_3.py >/dev/null && python3 inject_links_4.py >/dev/null && python3 inject_links_hi.py >/dev/null
python3 ../localize-chrome.py >/dev/null && python3 ../early-calc.py >/dev/null && python3 inject_links_r3.py >/dev/null
python3 ../add-disclaimer.py >/dev/null && python3 ../add-rate-check.py >/dev/null && python3 ../fix-lang-menu.py >/dev/null
python3 inject_links_5.py
python3 inject_links_6.py
python3 inject_links_bn.py  # after inject_links_6, which adds the Bengali income tax item this one anchors on
python3 inject_links_7.py
python3 inject_links_8.py
python3 inject_links_10.py
python3 inject_links_11.py
python3 inject_links_12.py
python3 inject_links_13.py
python3 inject_links_14.py  # ELSS calculator in menus, home pages and related lines
python3 inject_links_9.py
python3 inject_links_80d.py  # Section 80D calculator in menus, footer and related lines
python3 schemes_wire.py  # government schemes in menus, home cards, calculator pages, sitemaps, url-map, llms.txt
python3 seo_snippets.py
python3 retire_banks.py
python3 loan_deep.py >/dev/null
python3 misc_deep.py >/dev/null
python3 interest_deep.py
python3 savings_deep.py
python3 xirr_hibn.py
python3 interest_hibn.py >/dev/null
python3 tax_apply.py
python3 budget_wire.py  # Budget 2027 article cards, sitemap and url-map; does nothing until budget_day.sh has published it
python3 taxseason_links.py  # Jan–Mar "invest by 31 March 2027" links on the tax-saving pages; removes itself after that date
python3 hibn_legal_links.py  # hi/bn footers -> same-language privacy/terms; en hreflang; PO RD chip on hi/bn RD pages
python3 dedupe_pipeline.py
python3 desc_overrides.py  # plain factual descriptions for older en/hi/bn pages; feeds og_images
python3 title_year.py  # page-title year (Calculator 2027) on hand-maintained pages, same in en/hi/bn
python3 hreflang_sync.py >/dev/null  # en/hi/bn language links: complete, reciprocal, canonical targets; before og_images (og:locale:alternate)
python3 ../fix-lang-menu.py >/dev/null  # again, so the phone language menu follows the synced links
python3 og_images.py  # share images res/og/<lang>/<slug>.jpg + og/twitter tags; after every step that rewrites <head>
python3 twitter_basic.py  # minimal twitter tags for 404, offline and redirect stubs
python3 network_strip.py  # home-page "More from Nivesguru" product cards
python3 plain_body_copy.py  # last: older steps still emit lead fs-6 body copy
