# Instagram Stories: house style to reuse

The host liked the Christmas Night 2026 Stories (December 2026) and wants
this style used again. Reference set, sources and renders:

- `src/story-christmas-night-2026-01-cover.html` -> `story-christmas-night-2026-01-cover.png`
- `src/story-christmas-night-2026-02-format.html` -> `story-christmas-night-2026-02-format.png`
- `src/story-christmas-night-2026-03-rules.html` -> `story-christmas-night-2026-03-rules.png`

## Pipeline (do not invent a new one)

- Sources: Jekyll pages in `src/`, `layout: story`, one `story_type` per
  page, `permalink: /stories/<same filename>.html`, `sitemap: false`.
- Story types live in `_includes/story/` and are wired in
  `_layouts/story.html`. The two from this set:
  - `painting-cover`: a painting full bleed (background-size cover, never
    stretched) under a flat ink veil, then the cover block, the painting
    credit and the link bar.
  - `statement`: light ground, a mono label, then either a large headline
    (`headline:` list of lines, `<em>` in green italic) or large lines
    with 1px rules between them (`lines:` list).
- Their CSS sits in a `<style>` block inside each include. That keeps
  `assets/css/story.css` untouched, since that file is deployed with the site.
- Render: `node scripts/render-stories.js <scratch dir>`. It builds every
  story at 1080x1920 CSS px with device scale 3 (PNG 3240x5760) and stops
  if Cormorant Garamond or DM Mono did not load. Copy only the new PNGs
  into this folder, so the other renders are not rewritten.
- File names: `story-<slug>-NN-<part>.html` and `.png`, with the same
  base name for both. The PNGs sit in this folder and the sources in `src/`.
- `assets/social` is excluded from the site build, so these files are
  safe on main. Commit to main, then on `christmas-night-draft` (or any
  draft branch) run `git checkout main -- <files>`.

## Look

- The mark: the three chapter circles at the top left on every story
  (`{% include story/dots.html %}`). Use `dots_chapter: "none"` for an
  event outside the chapters, which leaves all three hollow.
- Type:
  - Cormorant Garamond 300 for display and body.
  - DM Mono 300 uppercase for labels, 25-27px, letter-spacing .10-.16em.
- Palette:
  - Grounds and text: #FDFCFA, #F7F5F0, #1A1814, #4A4640, #8A8480 (labels).
  - Green #2C4A3E for italics only.
  - Gold #8B6914, used sparingly.
  - No pure white or black, no gradients, no shadows; 1px #E2DED8 rules only.
- Never: hearts, em dashes, slide count badges, account tags, superlatives.
- Cover (`painting-cover`):
  - Ink veil about 0.62-0.66, so small type reads.
  - Text centred and set high: mono eyebrow, then the title at 172px
    weight 300 on two lines, italic year 64px, a 96px gold rule, a mono
    meta line and a mono gold line.
  - Use `painting_position` to keep the main figure whole and the text on
    a dark, quiet part of the painting.
  - Painting credit in small mono at the bottom left, above the link bar
    (`story/linkbar.html`, the site URL).
- Statement (`statement`):
  - Headline 138px weight 300, line-height 1.06, each line short enough
    not to wrap within the 872px column.
  - Rule lines 66px weight 300, 46px padding, a 1px rule above each line
    and below the last.
  - The block is centred vertically, with plenty of empty space.

## Checks before committing

- Open every PNG. Check nothing is clipped, nothing wraps that should
  not, the painting is not stretched, and there are no em dashes.
- For a blind tasting, the Stories must not name or hint at any wine,
  producer, grape, region or style, and must not list presenters.
