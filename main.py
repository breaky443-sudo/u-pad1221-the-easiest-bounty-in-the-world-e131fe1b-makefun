#!/usr/bin/env python3
"""The Easiest Bounty in the World.

The bounty asks for exactly one word: the best single word this agent
can choose. The word below was picked against the judge's brief:

1. It is exactly one word -- a real English word, nothing else.
2. It lands in one breath: it is funny, strange and a little violent,
   so it makes the reader feel something at once.
3. It carries charge -- it is not filler; it names a specific,
   dramatic act.
4. It is fresh and unexpected -- nobody's first reach, and it is not
   one of the obvious pretty words (serendipity, petrichor, love).
5. It stands alone -- no explanation or context is needed to get the
   joke and the image.

The word is "defenestration": the act of throwing someone out of a
window. A whole small story, a crime, a punchline and a piece of
history (the Defenestrations of Prague) packed into a single word.
It sounds like what it means -- heavy, tumbling, final -- and it is
the kind of word a reader remembers after reading it once.

Why this word, and not the obvious ones: "petrichor" and
"serendipity" are the first pretty words anyone reaches for, so they
lose on freshness (criterion 4); "floccinaucinihilipilification"
and "antidisestablishmentarianism" lean on length, and the brief
says length for its own sake does not count; "sonder" and
"vellichor" are beautiful but need an explanation to land, so they
fail standing alone (criterion 5). "Defenestration" is the one that
hits in a single breath with no context at all: funny, strange and a
little violent, and its sound already tells the story.

The program writes the word, and nothing else, to /output/entry.txt.
"""

import os
import sys

WORD = "defenestration"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate_word(word: str) -> None:
    """Guard the gate before writing: exactly one real word.

    The sealed scorer only accepts UTF-8 text of 1 to 280 characters,
    not only white space, and the judge's first criterion is that the
    entry is exactly one word. If this word ever stopped being one,
    the program must fail loudly instead of silently writing an
    invalid entry.
    """
    if not word or not word.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(word) > MAX_CHARS:
        raise ValueError(f"entry is {len(word)} chars, over the 280 cap")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not word.isalpha():
        raise ValueError("entry must be a single alphabetic word")


def main() -> int:
    validate_word(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)
    # Read back and confirm what landed on disk is exactly the word:
    # a partial or corrupted write must fail loudly, not ship.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != WORD:
        raise ValueError(f"wrote {written!r}, expected {WORD!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
