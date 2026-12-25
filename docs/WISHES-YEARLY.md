# Festival wish pages: yearly refresh

The wish pages (`/wishes` and `/<occasion>-wishes`, in English, Hindi and Bengali) are built to be reused every year.
URLs never change, and the wishes stay valid. Only the year, the dates and the occasion order change.

## Where things live

| What | File |
|---|---|
| Makar Sankranti, Republic Day, Saraswati Puja | `tools/page-generator/p_wishes.py` (the `O[...]` entries) |
| All other occasions | `tools/page-generator/wishes_data/w_*.py`: one `O = {}` per file, picked up automatically |
| Default year | `tools/page-generator/wish_helpers.py`: `YEAR` |
| One occasion on another year (e.g. Christmas 2026) | `year=` key on that occasion |
| Card maker (canvas, designs/motifs) | `assets/js/wish-card.js` |
| Checks (wish counts, scripts, digits, links) | `tools/page-generator/validate_wishes.py` |
| Sitemap, search, llms, sitemap.html, share-image list | `tools/page-generator/wire_wishes.py` |
| Share images (1200x630) | `tools/page-generator/og_wishes.cjs` writes `res/meta/<slug>.png` |
| Sample-card images (1080x1080 WebP) | `tools/page-generator/cards_wishes.cjs` writes `res/wishes/<slug>[-hi/-bn].webp` from the built `_site` |
| Calendar files | `p_wishes.py` writes `res/wishes/ics/<slug>[-hi/-bn].ics` and `festivals[-hi/-bn].ics` |
| Seasonal home banner | `wire_wishes.py` rewrites the `<!--ng-season-->` block on the three home pages |
| QA gate | `scripts/qa-wishes.cjs` |

## Every year, in October or November

1. Set `YEAR` in `wish_helpers.py` to the coming year, and drop any `year=` overrides that are now in the past.
2. Run `python3 tools/page-generator/next_year_dates.py <year>`: it prints the computed date for fixed-date, weekday-rule and Easter occasions and marks the rest CHECK. Then update the `iso=` date and the three `date=(en, hi, bn)` strings for each occasion. Then update any FAQ that names a date or a count (e.g. "78th Republic Day").
   - Lunar festivals move every year: Holi, Diwali, Durga Puja, Eid, Navratri, Raksha Bandhan and others. Check Drik Panchang, and a Bengali panjika for Bengal dates.
   - Fixed dates stay the same: 1 Jan, 26 Jan, 8 Mar, 14 Apr, 15 Aug, 5 Sep, 2 Oct, 14 Nov and 25 Dec. Only the weekday changes.
   - For Eid, keep the "(expected; depends on the moon sighting)" note.
3. Run `cd tools/page-generator && python3 validate_wishes.py <every module in LIVE>`. It must print OK. New modules go into the `LIVE` list in `p_wishes.py`.
4. Run `./build_taxseason.sh` (it builds the wish pages, wires them in and applies the site theme, header and menus; never run `p_wishes.py` on its own), then `node og_wishes.cjs`.
   Then from the repo root: migrate the changed pages, `npm run check`, `node tools/page-generator/cards_wishes.cjs` (sample-card images), `npm run check` again, and `node scripts/qa-wishes.cjs`. Publish only when it prints "all passed".
5. Run the usual checks: migrate-page, `npm run check`, verify-migration, sync-faq-schema. Bump the service-worker VERSION, then publish.
6. In Search Console, resubmit `sitemap.xml`, and request indexing for the next 3 or 4 occasions.

## Adding an occasion

Add `O['key'] = dict(...)` to a `wishes_data/w_*.py` file, copying the shape of `w_march.py`. Then:

- Run `validate_wishes.py` on that file.
- Add search synonyms to `KW` in `wire_wishes.py`.
- Rebuild and re-wire, as in step 4.
