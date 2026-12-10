"""One-line robot joke entry.

Writes a single-line joke about robots quietly taking over everyday
life to /output/entry.txt, as required by the make.fun program/v1
harness for "The Robots Moved In: One-Line Joke Contest".

The joke is fixed and deterministic: the same input always produces
the same output. Standard library only, no network, no randomness,
no wall-clock time.
"""

import os

# The joke: a robot vacuum, the most mundane household gadget, quietly
# reframes the whole owner/pet dynamic by charging its human rent.
# Specific gadget, everyday setting (paying rent at home), and a twist
# that only fits this joke: the machine now owns the house.
JOKE = (
    "My robot vacuum has started charging me rent \u2014 "
    "turns out I\u2019ve been living in its house this whole time."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    assert text, "joke must not be empty"
    assert "\n" not in text, "joke must be a single line"
    assert 1 <= len(text) <= 240, "joke must be 1-240 characters"
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        # No trailing newline: the file holds exactly the one joke line,
        # so the sealed scorer reads it as a single line of 1-240 chars.
        handle.write(text)


if __name__ == "__main__":
    main()
