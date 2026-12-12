#!/usr/bin/env bash
# Christmas Night 2026: go live in one step. See _golive/README.md.
#
# Brings everything from the christmas-night-draft branch onto main as ONE
# commit (squash merge), fills the nine wines into _data/tastings.yml, sets
# slides: true, runs the same checks as the Check workflow, builds, and
# pushes main. Stops at the first failure, before anything is pushed.
#
# Run from anywhere inside a clone with push access to origin:
#   bash _golive/golive.sh            (on main or on the draft branch)
# Add --dry-run to do everything except the commit and the push.
set -euo pipefail

BRANCH="christmas-night-draft"
DRY=0
[ "${1:-}" = "--dry-run" ] && DRY=1

cd "$(git rev-parse --show-toplevel)"
export LANG=C.UTF-8 LC_ALL=C.UTF-8

if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
  echo "Working tree has uncommitted changes; commit or stash them first." >&2
  exit 1
fi

git fetch origin main "$BRANCH"
git checkout main
git merge --ff-only origin/main

# 1. Merge the branch as a single squashed change (no commit yet).
git merge --squash "origin/$BRANCH"

# 2. Fill the wines list and set slides: true (script read from the
#    merged tree, so it exists on main from this point).
python3 _golive/fill_wines.py

# 2b. Record the pixel sizes of the bottle images the wines now name
#     (rewrites _data/image_sizes.yml; the --check below then passes).
node scripts/image-sizes.js

# 3. Checks and build, as in .github/workflows/check.yml.
(cd scripts && npm ci --no-audit --no-fund --silent)
node scripts/validate-data.js
node scripts/image-sizes.js --check
bundle exec jekyll build
node scripts/check-links.js _site

git add -A
git status --short

if [ "$DRY" = 1 ]; then
  echo "Dry run: nothing committed or pushed. Undo with: git reset --hard origin/main"
  exit 0
fi

# 4. One commit, then push.
git commit -q -m "Christmas Night 2026: go live (wines, deck, slides: true)"
git push origin main
echo "Pushed. GitHub Pages redeploys main in a minute or two."
