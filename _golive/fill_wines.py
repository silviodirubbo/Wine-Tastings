#!/usr/bin/env python3
"""Fill the Christmas Night 2026 wines into _data/tastings.yml and set
slides: true. Part of the go-live step (_golive/README.md).

Reads the wines from _data/christmas_night_2026.yml and writes, for each,
only the standard tastings.yml fields (name, producer, vintage,
appellation, blend, colour, country, region, url, image), replacing the blind
placeholder list of the christmas-night-2026 entry. The rest of the file
is left byte for byte as it is (comments and other entries included).

Usage, from the repository root:  python3 _golive/fill_wines.py
Exits non-zero, changing nothing, if the entry or its blocks are not
where they are expected.
"""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TASTINGS = ROOT / "_data" / "tastings.yml"
WINES = ROOT / "_data" / "christmas_night_2026.yml"
SLUG = "christmas-night-2026"
FIELDS = ["name", "producer", "vintage", "appellation", "blend", "colour", "country", "region", "url", "image"]


def q(v):
    """A YAML scalar: numbers bare, everything else double-quoted."""
    if isinstance(v, int):
        return str(v)
    return json.dumps(str(v), ensure_ascii=False)


def main():
    wines = yaml.safe_load(WINES.read_text(encoding="utf-8"))["wines"]
    text = TASTINGS.read_text(encoding="utf-8")

    start = text.find(f"- slug: {SLUG}\n")
    if start < 0:
        sys.exit(f"no entry with slug {SLUG}")
    nxt = text.find("\n- slug: ", start + 1)
    end = len(text) if nxt < 0 else nxt + 1
    entry = text[start:end]

    if entry.count("  slides: false\n") != 1:
        sys.exit("expected exactly one 'slides: false' line in the entry")
    entry = entry.replace("  slides: false\n", "  slides: true\n")

    w0 = entry.find("  wines:\n")
    if w0 < 0:
        sys.exit("no wines block in the entry")
    lines = []
    for w in wines:
        first = True
        for f in FIELDS:
            if w.get(f) in (None, ""):
                continue
            lines.append(("    - " if first else "      ") + f"{f}: {q(w[f])}")
            first = False
    entry = entry[:w0] + "  wines:\n" + "\n".join(lines) + "\n\n"

    TASTINGS.write_text(text[:start] + entry + text[end:], encoding="utf-8")

    # Re-read and check the result.
    data = yaml.safe_load(TASTINGS.read_text(encoding="utf-8"))
    t = next(x for x in data if x["slug"] == SLUG)
    assert t["slides"] is True, "slides not set"
    assert len(t["wines"]) == len(wines) == 9, "expected 9 wines"
    assert [w["name"] for w in t["wines"]] == [w["name"] for w in wines], "order differs"
    print(f"{SLUG}: {len(wines)} wines written, slides: true")


if __name__ == "__main__":
    main()
