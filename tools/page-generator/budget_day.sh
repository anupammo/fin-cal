#!/usr/bin/env bash
# Budget day (1 February 2027): publish "Budget 2027: what changed for your income tax" in English,
# Hindi and Bengali and wire it into the site. Checklist: docs/BUDGET-DAY.md.
#
#   1. Edit BUDGET_2027 in budget_2027_draft.py with the announced values (check them first with
#      python3 budget_2027_draft.py, which writes drafts/ only).
#   2. cd tools/page-generator && ./budget_day.sh            # NG_DATE defaults to 2027-02-01
#      cd tools/page-generator && ./budget_day.sh --verify   # also runs every site check
#
# What it does (safe to re-run; a second run changes nothing):
#   - refuses while BUDGET_2027 still equals tax_rules.CURRENT, or once the calculators have been
#     switched to the new rules (the "before" column would then be wrong);
#   - writes budget-2027.html, hi/budget-2027.html, bn/budget-2027.html (dated NG_DATE);
#   - runs the whole page pipeline (build_taxseason.sh) three times (the third must change nothing): menus, theme, logo, PWA tags, share
#     images (og_images.py), and budget_wire.py, which adds the "What Budget 2027 changed" cards to the
#     tax hub and income tax calculator pages (en/hi/bn) and the 3 URLs to sitemap.xml,
#     docs/url-map.txt, sitemap.html and src/llms.njk;
#   - mirrors every changed page into the Eleventy source (node scripts/migrate-page.mjs).
# It does NOT switch the calculators to the new rules: that happens from 1 April 2027 (README step 5
# in budget_2027_draft.py). Nothing is committed or pushed.
set -euo pipefail
cd "$(dirname "$0")"
DATE="${NG_DATE:-2027-02-01}"
VERIFY=0
[ "${1:-}" = "--verify" ] && VERIFY=1

rm -rf ../../_x  # left over from an interrupted --verify
NG_DATE="$DATE" python3 -c 'import sys, budget_2027_draft as d; w = d.check_publish(); w and sys.exit("budget_day: " + w)'

echo "== drafts (for comparison) and the three articles, dated $DATE"
NG_DATE="$DATE" python3 budget_2027_draft.py
NG_DATE="$DATE" python3 budget_2027_draft.py --publish

snapshot() { (cd ../.. && { git status --porcelain --untracked-files=all; git diff HEAD --binary;
  git ls-files -o --exclude-standard -z -- . ':(exclude)node_modules' ':(exclude)_x' | xargs -0 -r sha1sum; } | sha1sum) ; }

# A new Hindi/Bengali page needs two runs: some menu items are added by a step that anchors on an item
# a later step inserts. The third run is the check: it must change nothing.
for run in 1 2; do
  echo "== page pipeline, run $run"
  env -u NG_DATE ./build_taxseason.sh > /dev/null
done
before="$(snapshot)"
echo "== page pipeline, run 3 (must change nothing)"
env -u NG_DATE ./build_taxseason.sh > /dev/null
if [ "$before" != "$(snapshot)" ]; then
  echo "budget_day: the third pipeline run changed files; investigate before publishing:" >&2
  (cd ../.. && git status --short) >&2
  exit 1
fi
rm -rf __pycache__ ../__pycache__

cd ../..
mapfile -t pages < <(git status --porcelain --untracked-files=all | sed 's/^...//' \
  | grep -E '^((hi|bn)/)?[^/]+\.html$' || true)
if [ "${#pages[@]}" -gt 0 ]; then
  echo "== mirroring ${#pages[@]} changed page(s) into src/"
  node scripts/migrate-page.mjs "${pages[@]}" > /dev/null
fi

if [ "$VERIFY" = 1 ]; then
  echo "== checks"
  ok=1
  npm run check || ok=0
  git checkout -- css/bootstrap-purged.min.css
  node scripts/verify-migration.mjs | tail -3 || ok=0
  python3 tools/sync-faq-schema.py || ok=0
  scripts/build-pages.sh _x > /dev/null
  # build-pages.sh copies committed files only: add today's new, not yet committed pages and images
  git ls-files -o --exclude-standard -z -- . ':(exclude)_x' ':(exclude)node_modules' ':(exclude)src' ':(exclude)tools' ':(exclude)scripts' ':(exclude)docs' \
    | grep -zv '\.md$' | xargs -0 -r cp --parents -t _x
  python3 scripts/check-pages.py _x || ok=0
  rm -rf _x
  [ "$ok" = 1 ] || { echo "budget_day: a check failed (see above)" >&2; exit 1; }
fi

echo
echo "Published (not committed):"
for p in budget-2027 hi/budget-2027 bn/budget-2027; do echo "  https://nivesguru.in/$p"; done
echo "Changed files:"
git status --short | sed 's/^/  /'
echo "Next: open the three pages and check every number against the Budget speech and Finance Bill"
echo "(docs/BUDGET-DAY.md), then commit. The calculators still use FY $(python3 -c 'import sys; sys.path.insert(0, "tools/page-generator"); import tax_rules; print(tax_rules.CURRENT["fy"])') rules until the 1 April switch."
