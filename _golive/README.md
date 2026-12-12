# Christmas Night 2026: going live

This folder exists only on the `christmas-night-draft` branch until the
evening. Jekyll ignores folders whose name starts with an underscore, so
nothing here is ever built into `_site`.

## What is where

Since the preview commit of 7 December (1742ae2 on `main`), the deck, its
data file and the QR codes are on both branches, with identical content:
the full deck is reachable on the live site by its direct URL, but nothing
links to it (`tastings.yml` keeps the blind placeholders and
`slides: false`).

| On `main` and `christmas-night-draft` (same content) | On `christmas-night-draft` only |
| --- | --- |
| `_tastings/christmas-night-2026.html`: cover, format, order of service, then the wine slides | `_golive/`: this README, `DOSSIER.md`, `fill_wines.py`, `golive.sh` |
| `_data/christmas_night_2026.yml`: wines, presenters, maps, QR, card rows | the README pointer to this folder |
| `assets/tastings/christmas-night-2026/qr_*.png` (8 QR codes) | |
| `tastings.yml`: 9 blind placeholders, `slides: false`, 12 guests | |

Keep any later change to the deck or the data file identical on both
branches (commit on the draft branch, then
`git checkout christmas-night-draft -- <files>` on `main`), so the squash
merge below stays clean.

## The wine slides

Built entirely from each wine's `maps` list in the data file, broad to
close, one slide per entry:

1. first entry, the country map: counter, "Wine N", presenters, nothing
   else (the tag is the country name);
2. every other entry: its own map next to the full card (counter,
   appellation, name, producer, bottle, rows, QR). The card is the same
   on each of these slides; only the map changes. A wine with a single
   map repeats it on a second slide, with the card.

So the slide count of a wine is the length of its list (at least 2), and
changing it is a data edit. An entry with an empty or missing file shows
"Map to be supplied" with its tag (none does today). Today: 28 wine
slides, 32 in all (cover, the evening, the wines, then two closing
slides: Merry Christmas, all nine bottles with producer and vintage, also
built from the data file; then Thank you).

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
   (standard fields only, bottle `image` included) and sets
   `slides: true`;
4. `node scripts/image-sizes.js`: records the bottle sizes in
   `_data/image_sizes.yml`;
5. runs `scripts/validate-data.js`, `scripts/image-sizes.js --check`,
   `bundle exec jekyll build` and `scripts/check-links.js _site`;
6. commits everything as ONE commit on `main` and pushes it.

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

- Every map is in place (no "Map to be supplied" left). To add one: put
  the file in `assets/tastings/<folder>/` (for a new map,
  `assets/tastings/christmas-night-2026/`), then set its `file` (path from
  `<folder>/`) and `tag` in that wine's `maps` list in
  `_data/christmas_night_2026.yml`. To add or drop a slide, add or delete a
  `maps` entry; the deck needs no edit. Commit on this branch, then bring
  the file to `main` as above.
- Bottle pictures are included: nine 250 x 750 transparent PNGs in
  `assets/tastings/christmas-night-2026/bottle_<name>.png`, named by each
  wine's `image` field in the data file. The deck shows them on the card
  slide only. At go-live `fill_wines.py` copies `image` into
  `tastings.yml` (so the Wines page shows the bottles) and `golive.sh`
  runs `node scripts/image-sizes.js` to record their sizes before the
  checks. To replace one, overwrite the file with a PNG of the same size
  and commit it on both branches as above.
- The card shows "Fully booked" through `force_fully_booked: true` on
  `main` (a display override; `_data/availability.yml` keeps the real
  count and is not edited by hand). The daily status sync removes the
  override once the tasting is past.
