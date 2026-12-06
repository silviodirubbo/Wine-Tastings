# Christmas Night 2026: going live

This folder exists only on the `christmas-night-draft` branch until the
evening. Jekyll ignores folders whose name starts with an underscore, so
nothing here is ever built into `_site`.

## What is where

| On `main` (public now) | On `christmas-night-draft` only |
| --- | --- |
| Deck: cover, format, order of service (numbers and presenters) | Deck: plus 18 wine slides (intro and detail per wine) |
| `tastings.yml`: 9 blind placeholders, `slides: false`, 12 guests | `_data/christmas_night_2026.yml`: wines, presenters, maps, QR, card rows |
| | `assets/tastings/christmas-night-2026/qr_*.png` (8 QR codes) |
| | `_golive/`: this README, `DOSSIER.md`, `fill_wines.py`, `golive.sh` |

The branch was cut from `main` after the blind commit, so the squash merge
below applies cleanly. The `tastings.yml` entry is the same on both until
go-live.

## Go live (one step)

From a clone with push access, on any branch, clean working tree:

```
git fetch origin christmas-night-draft
git checkout christmas-night-draft
bash _golive/golive.sh
```

What it does, in order, stopping before any push if a step fails:

1. updates `main` from origin;
2. `git merge --squash origin/christmas-night-draft` (no commit yet);
3. `python3 _golive/fill_wines.py`: replaces the nine placeholders of
   `christmas-night-2026` in `_data/tastings.yml` with the nine wines
   (standard fields only) and sets `slides: true`;
4. runs `scripts/validate-data.js`, `scripts/image-sizes.js --check`,
   `bundle exec jekyll build` and `scripts/check-links.js _site`;
5. commits everything as ONE commit on `main` and pushes it.

To rehearse without committing or pushing: `bash _golive/golive.sh --dry-run`,
then `git reset --hard origin/main` to undo.

Equivalent command sequence, if you prefer to type it:

```
git fetch origin main christmas-night-draft
git checkout main && git merge --ff-only origin/main
git merge --squash origin/christmas-night-draft
python3 _golive/fill_wines.py
(cd scripts && npm ci) && node scripts/validate-data.js && node scripts/image-sizes.js --check
LANG=C.UTF-8 bundle exec jekyll build && node scripts/check-links.js _site
git add -A && git commit -m "Christmas Night 2026: go live (wines, deck, slides: true)"
git push origin main
```

## Before going live

- Missing maps (see `DOSSIER.md`): a Spain or Toro map for wine 7 (its
  slides show "Map to be supplied" until a file is named in the data), and
  closer Champagne and Sauternes maps for wines 2 and 9 (they show the
  France map). To add one: put the file in
  `assets/tastings/christmas-night-2026/`, set `area_map` or `detail_map`
  in `_data/christmas_night_2026.yml`, commit on this branch.
- No bottle pictures. Adding them needs an `image` field in the data
  file, a copy of it in `FIELDS` in `fill_wines.py`, and
  `node scripts/image-sizes.js` (the Check workflow compares the table).
- `_data/availability.yml` still reads 9 taken (from the last calendar
  sync), so the public card shows "3 places available" against the new
  capacity of 12 until the sync counts the current invites. Do not edit
  it by hand (README, step 7).
