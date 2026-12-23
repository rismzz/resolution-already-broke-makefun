#!/usr/bin/env python3
"""Write one funny line confessing a New Year's resolution already broken.

The joke: the resolution was presence itself -- phone away at dinner.
It dies by dessert, when the bread gets photographed and captioned
"so present right now" for the group chat. The proof of presence
required leaving the moment, which is the twist.
"""
import os

# Chosen over doomscrolling-in-bed, buying-a-book-about-not-buying-books,
# arguing-with-strangers-online and snoozing-the-alarm candidates: the
# bread photo is the most specific, visual and original of the set, and
# the caption lands as the killer last beat.
LINE = (
    "My resolution was to be present, phone away at dinner; "
    "by dessert I'd photographed the bread and captioned it "
    "'so present right now' for the group chat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
