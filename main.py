"""A Dog's One-Line Yelp Review.

Writes a single one-line Yelp review, written by a dog about a piece
of dropped cheese, to /output/entry.txt.
"""

import os

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2605 The cheese hit the floor, my human yelled "
    "'NO,' and I have never eaten faster in my life. "
    "Five stars \u2014 would disobey again."
)


def main() -> None:
    # Gate: 1-200 chars, one line, not only whitespace.
    assert 1 <= len(REVIEW) <= 200, len(REVIEW)
    assert "\n" not in REVIEW and REVIEW.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
