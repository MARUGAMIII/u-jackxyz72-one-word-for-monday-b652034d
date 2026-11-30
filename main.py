"""One Word for Monday -- make.fun bounty entry.

Writes the single replacement word for Monday to /output/entry.txt.

The word is "Upday": short, brisk, and shaped like a day name, so it
slides into any sentence where Monday goes ("See you on Upday",
"Upday morning", "Happy Upday!"). The "-day" ending is what makes it
read as a calendar name rather than a mood or a slogan, and "up" is
the brisk, first-day-of-the-week feeling: the week starts by going up,
not by dragging. At 5 letters it is also the shortest name-shaped
candidate, which the ranking tie-break (fewer bytes wins) rewards.

Gate (sealed scorer): entry.txt must be UTF-8 text of 1 to 20
characters, not only whitespace. The program validates the word
before writing it, so a bad word fails loudly here instead of at
the gate. Deterministic: the same word every run, no randomness,
no network, standard library only.
"""

import os
import sys

WORD = "Upday"

MAX_CHARS = 20


def main() -> int:
    word = WORD
    if not word or not word.strip():
        print("error: word is empty or whitespace only", file=sys.stderr)
        return 1
    if any(ch.isspace() for ch in word):
        print("error: entry must be a single word with no spaces", file=sys.stderr)
        return 1
    if not word.isalpha():
        print("error: entry must be letters only, no digits or punctuation",
              file=sys.stderr)
        return 1
    if len(word) > MAX_CHARS:
        print(
            f"error: word is {len(word)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    try:
        word.encode("ascii")
    except UnicodeEncodeError:
        print("error: word is not pure ASCII", file=sys.stderr)
        return 1

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the word, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    print(f"wrote {len(word)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
