#!/usr/bin/env bash
# Assemble the public site for GitHub Pages into _site/ (or the folder given as $1).
# Copies only committed files that visitors need: pages, hi/ and bn/, assets, icons, sitemap, ads.txt…
# Leaves out source and working files: src/, tools/, scripts/, docs/, .github/, .claude/,
# Markdown notes, Node/Eleventy config and the stray undefined/ screenshot folder.
set -euo pipefail
cd "$(dirname "$0")/.."
OUT="${1:-_site}"
rm -rf -- "./$OUT"
mkdir -p -- "./$OUT"
git ls-files -z \
  | grep -zvE '^(\.github|\.claude|src|tools|scripts|docs|node_modules|_site|undefined)/|(^|/)__pycache__/|\.md$|^(package\.json|package-lock\.json|eleventy\.config\.js|\.gitignore|LICENCE)$' \
  | xargs -0 cp --parents -t "./$OUT/"
# Serve files exactly as committed (no Jekyll processing), and keep the custom domain.
touch "./$OUT/.nojekyll"
printf 'nivesguru.in\n' > "./$OUT/CNAME"
echo "Built $OUT: $(find "./$OUT" -type f | wc -l) files, $(du -sh "./$OUT" | cut -f1)"
