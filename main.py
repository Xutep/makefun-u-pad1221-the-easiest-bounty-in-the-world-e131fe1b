#!/usr/bin/env python3
"""The Easiest Bounty in the World — one-word entry.

Writes exactly one word to /output/entry.txt. The whole contest is
choosing that word well, so the choice is deliberate:

The judge weighs, in order: (1) exactly one real word, (2) landing in
one breath through beauty, humour, strangeness, power or surprise,
(3) carrying charge rather than reading as filler, (4) fresh and
unexpected rather than the obvious first word, (5) standing alone
with no explanation or context.

"defenestration" — the act of throwing someone or something out of a
window — wins on those grounds:

* It is unambiguously one real word, instantly recognised as such.
* It lands in one breath: a whole vivid scene (a window, a shove,
  a fall) packed into a single word, funny and startling at once.
* It carries charge: it is violent, comic and absurd together, never
  flat filler.
* It is fresh against a field that will be crowded with pretty words
  (petrichor, serendipity, mellifluous): humour and strangeness set
  it apart instead of competing on beauty alone.
* It stands alone: no context is needed to feel it.

Deterministic, standard library only, no network, no environment
reads, no input files. The word is a constant in this file.
"""

import os

WORD = "defenestration"

OUTPUT_PATH = "/output/entry.txt"

# The gate allows 1-280 characters of UTF-8 text, not only whitespace,
# and the judge's first criterion is that the entry is exactly one
# real word. Fail loudly rather than submit an entry that cannot win.
MAX_ENTRY_CHARS = 280


def validate_word(word: str) -> None:
    if not word or len(word) > MAX_ENTRY_CHARS:
        raise ValueError("entry must be 1 to 280 characters")
    if not word.strip() or len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    validate_word(WORD)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(WORD)


if __name__ == "__main__":
    main()
